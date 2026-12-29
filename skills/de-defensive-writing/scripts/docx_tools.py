#!/usr/bin/env python3
"""Zero-dependency OOXML (.docx) inspection, extraction, and format-preserving rewrite tool.

Subcommands:
  dump    <input.docx> <output.json>
  apply   <src.docx> <rewrites_json_or_dir> <dst.docx>
  inspect <file.docx>
"""

import argparse
import copy
import json
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"

COMMON_NAMESPACES = {
    "w": W_NS,
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "wp14": "http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "pic": "http://schemas.openxmlformats.org/drawingml/2006/picture",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "v": "urn:schemas-microsoft-com:vml",
    "o": "urn:schemas-microsoft-com:office:office",
    "w14": "http://schemas.microsoft.com/office/word/2010/wordml",
    "w15": "http://schemas.microsoft.com/office/word/2012/wordml",
    "wpc": "http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas",
    "wpg": "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup",
    "wps": "http://schemas.microsoft.com/office/word/2010/wordprocessingShape",
}

for _prefix, _uri in COMMON_NAMESPACES.items():
    ET.register_namespace(_prefix, _uri)

CITATION_RE = re.compile(r"(\[\d+(?:[,，\-–]\d+)*\])")


def _register_original_namespaces(xml_bytes):
    """Preserve any additional namespace prefixes declared in the source XML."""
    text = xml_bytes.decode("utf-8", errors="ignore")
    for m in re.finditer(r'xmlns:([A-Za-z0-9_.\-]+)="([^"]+)"', text):
        prefix, uri = m.group(1), m.group(2)
        if not prefix.startswith("ns"):
            try:
                ET.register_namespace(prefix, uri)
            except ValueError:
                pass


def _para_text(p_elem):
    return "".join(t.text for t in p_elem.findall(f".//{{{W_NS}}}t") if t.text)


def _has_graphic(p_elem):
    return (
        p_elem.find(f".//{{{W_NS}}}drawing") is not None
        or p_elem.find(f".//{{{W_NS}}}pict") is not None
    )


def _extract_base_rpr(p_elem):
    for r in p_elem.findall(f"./{{{W_NS}}}r"):
        rpr = r.find(f"./{{{W_NS}}}rPr")
        if rpr is not None and rpr.find(f"./{{{W_NS}}}vertAlign") is None:
            return copy.deepcopy(rpr)
    return None


def _build_superscript_rpr(base_rpr=None):
    if base_rpr is not None:
        rpr = copy.deepcopy(base_rpr)
        va = rpr.find(f"./{{{W_NS}}}vertAlign")
        if va is None:
            va = ET.SubElement(rpr, f"{{{W_NS}}}vertAlign")
        va.set(f"{{{W_NS}}}val", "superscript")
        return rpr
    rpr = ET.Element(f"{{{W_NS}}}rPr")
    ET.SubElement(
        rpr,
        f"{{{W_NS}}}rFonts",
        {
            f"{{{W_NS}}}ascii": "Times New Roman",
            f"{{{W_NS}}}hAnsi": "Times New Roman",
            f"{{{W_NS}}}eastAsia": "宋体",
            f"{{{W_NS}}}cs": "Times New Roman",
        },
    )
    ET.SubElement(rpr, f"{{{W_NS}}}color", {f"{{{W_NS}}}val": "000000"})
    ET.SubElement(rpr, f"{{{W_NS}}}sz", {f"{{{W_NS}}}val": "24"})
    ET.SubElement(rpr, f"{{{W_NS}}}szCs", {f"{{{W_NS}}}val": "24"})
    ET.SubElement(rpr, f"{{{W_NS}}}vertAlign", {f"{{{W_NS}}}val": "superscript"})
    return rpr


def set_paragraph_text_preserve_format(p_elem, new_text):
    """Replace paragraph text while keeping pPr, non-superscript rPr, bookmarks, and superscript [n] runs."""
    if _has_graphic(p_elem):
        raise ValueError("Refusing to overwrite paragraph containing drawing/pict graphic.")

    ppr = p_elem.find(f"./{{{W_NS}}}pPr")
    bookmarks_start = [copy.deepcopy(el) for el in p_elem.findall(f"./{{{W_NS}}}bookmarkStart")]
    bookmarks_end = [copy.deepcopy(el) for el in p_elem.findall(f"./{{{W_NS}}}bookmarkEnd")]
    base_rpr = _extract_base_rpr(p_elem)

    for child in list(p_elem):
        if child is not ppr:
            p_elem.remove(child)

    for bm in bookmarks_start:
        p_elem.append(bm)

    parts = CITATION_RE.split(new_text)
    for part in parts:
        if not part:
            continue
        r = ET.SubElement(p_elem, f"{{{W_NS}}}r")
        if CITATION_RE.fullmatch(part):
            r.append(_build_superscript_rpr(base_rpr))
        elif base_rpr is not None:
            r.append(copy.deepcopy(base_rpr))
        t = ET.SubElement(r, f"{{{W_NS}}}t")
        if part.startswith(" ") or part.endswith(" "):
            t.set(f"{{{XML_NS}}}space", "preserve")
        t.text = part

    for bm in bookmarks_end:
        p_elem.append(bm)


def _sync_toc_titles(root, toc_sync):
    """Replace matching visible text inside TOC paragraphs without touching PAGEREF field codes."""
    if not toc_sync:
        return 0
    updated = 0
    for t_elem in root.findall(f".//{{{W_NS}}}t"):
        if not t_elem.text:
            continue
        orig = t_elem.text
        new_val = orig
        for old_title, new_title in toc_sync.items():
            if old_title in new_val:
                new_val = new_val.replace(old_title, new_title)
        if new_val != orig:
            t_elem.text = new_val
            updated += 1
    return updated


def _enable_update_fields(settings_bytes):
    _register_original_namespaces(settings_bytes)
    sroot = ET.fromstring(settings_bytes)
    uf = sroot.find(f"./{{{W_NS}}}updateFields")
    if uf is None:
        uf = ET.SubElement(sroot, f"{{{W_NS}}}updateFields")
    uf.set(f"{{{W_NS}}}val", "true")
    return ET.tostring(sroot, encoding="utf-8", xml_declaration=True)


def _load_rewrites(path):
    paras = {}
    tables = {}
    toc_sync = {}
    files = []
    if os.path.isdir(path):
        for name in sorted(os.listdir(path)):
            if name.endswith(".json"):
                files.append(os.path.join(path, name))
    elif os.path.isfile(path):
        files.append(path)
    else:
        raise FileNotFoundError(f"Rewrites path not found: {path}")

    for fp in files:
        with open(fp, encoding="utf-8") as f:
            data = json.load(f)
        paras.update(data.get("paras", {}))
        tables.update(data.get("tables", {}))
        toc_sync.update(data.get("toc_sync", {}))
    return paras, tables, toc_sync


def cmd_dump(args):
    with zipfile.ZipFile(args.input, "r") as z:
        xml_bytes = z.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    body = root.find(f"{{{W_NS}}}body")

    paras = {}
    tables = {}
    meta = []
    p_idx = 0
    t_idx = 0
    for child in body:
        tag = child.tag.split("}")[-1]
        if tag == "p":
            txt = _para_text(child)
            pstyle_el = child.find(f"./{{{W_NS}}}pPr/{{{W_NS}}}pStyle")
            style = pstyle_el.attrib.get(f"{{{W_NS}}}val", "") if pstyle_el is not None else ""
            has_img = _has_graphic(child)
            paras[str(p_idx)] = txt
            meta.append({
                "idx": p_idx,
                "style": style,
                "has_graphic": has_img,
                "chars": len(txt),
            })
            p_idx += 1
        elif tag == "tbl":
            rows = []
            for r in child.findall(f"./{{{W_NS}}}tr"):
                cells = []
                for tc in r.findall(f"./{{{W_NS}}}tc"):
                    ctext = "\n".join(_para_text(p) for p in tc.findall(f"./{{{W_NS}}}p"))
                    cells.append(ctext)
                rows.append(cells)
            tables[str(t_idx)] = rows
            t_idx += 1

    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump({"paras": paras, "tables": tables, "meta": meta}, f, ensure_ascii=False, indent=2)
    print(f"Dumped {p_idx} paragraphs and {t_idx} tables -> {args.output}")


def cmd_apply(args):
    src = os.path.abspath(args.src)
    dst = os.path.abspath(args.dst)
    if src == dst:
        raise ValueError("Refusing to overwrite source .docx in place. Specify a new output path.")

    paras, tables, toc_sync = _load_rewrites(args.rewrites)
    os.makedirs(os.path.dirname(dst), exist_ok=True)

    applied_p = 0
    applied_t = 0
    toc_updates = 0

    with zipfile.ZipFile(src, "r") as zin:
        doc_bytes = zin.read("word/document.xml")
        _register_original_namespaces(doc_bytes)
        root = ET.fromstring(doc_bytes)
        body = root.find(f"{{{W_NS}}}body")

        p_idx = 0
        t_idx = 0
        for child in body:
            tag = child.tag.split("}")[-1]
            if tag == "p":
                k = str(p_idx)
                if k in paras:
                    set_paragraph_text_preserve_format(child, paras[k])
                    applied_p += 1
                p_idx += 1
            elif tag == "tbl":
                k = str(t_idx)
                if k in tables:
                    new_rows = tables[k]
                    tr_list = child.findall(f"./{{{W_NS}}}tr")
                    if len(tr_list) != len(new_rows):
                        raise ValueError(
                            f"TBL[{k}] row count mismatch: src={len(tr_list)}, rewrite={len(new_rows)}"
                        )
                    for ri, tr in enumerate(tr_list):
                        tc_list = tr.findall(f"./{{{W_NS}}}tc")
                        if len(tc_list) != len(new_rows[ri]):
                            raise ValueError(
                                f"TBL[{k}] row {ri} col count mismatch: src={len(tc_list)}, rewrite={len(new_rows[ri])}"
                            )
                        for ci, tc in enumerate(tc_list):
                            p_list = tc.findall(f"./{{{W_NS}}}p")
                            if p_list:
                                set_paragraph_text_preserve_format(p_list[0], new_rows[ri][ci])
                                for extra_p in p_list[1:]:
                                    tc.remove(extra_p)
                    applied_t += 1
                t_idx += 1

        if toc_sync:
            toc_updates = _sync_toc_titles(root, toc_sync)

        new_doc_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=True)

        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                if item.filename == "word/document.xml":
                    zout.writestr(item, new_doc_bytes)
                elif item.filename == "word/settings.xml" and toc_sync:
                    zout.writestr(item, _enable_update_fields(zin.read(item.filename)))
                else:
                    zout.writestr(item, zin.read(item.filename))

    print(
        f"Applied {applied_p} paragraphs, {applied_t} tables, {toc_updates} TOC text updates -> {dst}"
    )


def cmd_inspect(args):
    with zipfile.ZipFile(args.file, "r") as z:
        names = z.namelist()
        xml_errors = []
        ns0_files = []
        for n in names:
            if n.endswith((".xml", ".rels")):
                raw = z.read(n)
                try:
                    ET.fromstring(raw)
                except ET.ParseError as exc:
                    xml_errors.append(f"{n}: {exc}")
                if b"ns0:" in raw:
                    ns0_files.append(n)

        root = ET.fromstring(z.read("word/document.xml"))
        body = root.find(f"{{{W_NS}}}body")
        ps = [c for c in body if c.tag.endswith("}p")]
        tbls = [c for c in body if c.tag.endswith("}tbl")]
        media = [n for n in names if n.startswith("word/media/")]
        drawings = root.findall(f".//{{{W_NS}}}drawing")
        picts = root.findall(f".//{{{W_NS}}}pict")
        bookmarks = root.findall(f".//{{{W_NS}}}bookmarkStart")
        sups = root.findall(f".//{{{W_NS}}}vertAlign[@{{{W_NS}}}val='superscript']")

    print(f"File: {args.file}")
    print(f"  Body paragraphs: {len(ps)}")
    print(f"  Tables: {len(tbls)}")
    print(f"  Media assets: {len(media)}")
    print(f"  Drawings/Picts: {len(drawings)}/{len(picts)}")
    print(f"  Bookmarks: {len(bookmarks)}")
    print(f"  Superscript runs: {len(sups)}")
    print(f"  XML parse errors: {len(xml_errors)}")
    print(f"  ns0 namespace pollution files: {len(ns0_files)}")

    if xml_errors:
        for err in xml_errors:
            print(f"    [ERR] {err}")
    if ns0_files:
        for fn in ns0_files:
            print(f"    [WARN] ns0: found in {fn}")
    if xml_errors or ns0_files:
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Zero-dependency OOXML (.docx) dump, format-preserving apply, and inspect tool."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_dump = sub.add_parser("dump", help="Extract paragraphs and tables to JSON.")
    p_dump.add_argument("input", help="Input .docx path")
    p_dump.add_argument("output", help="Output .json path")
    p_dump.set_defaults(func=cmd_dump)

    p_apply = sub.add_parser("apply", help="Apply rewrite JSON(s) into a new .docx copy.")
    p_apply.add_argument("src", help="Source .docx path (read-only)")
    p_apply.add_argument("rewrites", help="Single rewrite .json file or directory of .json files")
    p_apply.add_argument("dst", help="Destination .docx path (must differ from src)")
    p_apply.set_defaults(func=cmd_apply)

    p_inspect = sub.add_parser("inspect", help="Validate .docx XML integrity and formatting counts.")
    p_inspect.add_argument("file", help="Target .docx path")
    p_inspect.set_defaults(func=cmd_inspect)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
