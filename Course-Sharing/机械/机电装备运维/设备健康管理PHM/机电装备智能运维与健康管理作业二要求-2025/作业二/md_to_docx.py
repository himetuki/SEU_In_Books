import os
import re
import zipfile
from xml.sax.saxutils import escape
from typing import List, Dict

ROOT = os.path.dirname(__file__)
MD_PATH = os.path.join(ROOT, "report.md")
DOCX_PATH = os.path.join(ROOT, "report.docx")


def parse_markdown(md_text: str) -> List[Dict[str, str]]:
    # Simple markdown-to-structure parser (headings, bullets, text, blank)
    lines = md_text.splitlines()
    items: List[Dict[str, str]] = []

    link_pattern = re.compile(r"\[([^\]]+)\]\([^\)]+\)")
    image_pattern = re.compile(r"!\[([^\]]*)\]\(([^\)]+)\)")

    for raw in lines:
        line = raw.rstrip("\n")
        line = image_pattern.sub(lambda m: f"[图] {m.group(1) or 'image'} ({m.group(2)})", line)
        line = link_pattern.sub(lambda m: m.group(1), line)
        stripped = line.strip()

        if not stripped:
            items.append({"type": "blank", "text": ""})
            continue

        if stripped.startswith("## "):
            items.append({"type": "heading1", "text": stripped[3:].strip()})
            continue
        if stripped.startswith("### "):
            items.append({"type": "heading2", "text": stripped[4:].strip()})
            continue
        if re.match(r"^\d+\.\s+", stripped):
            # Treat numbered section titles as heading2
            text = re.sub(r"^\d+\.\s+", "", stripped, count=1)
            items.append({"type": "heading2", "text": text})
            continue
        if stripped.startswith("- "):
            items.append({"type": "bullet", "text": stripped[2:].strip()})
            continue

        items.append({"type": "text", "text": stripped})
    return items


def make_document_xml(blocks: List[Dict[str, str]]) -> str:
    def p(style: str = None, text: str = "", bold: bool = False):
        # Build a paragraph XML snippet.
        r_pr = "" if not bold else "<w:rPr><w:b/></w:rPr>"
        p_pr = f"<w:pPr><w:pStyle w:val=\"{style}\"/></w:pPr>" if style else ""
        return (
            f"<w:p>{p_pr}<w:r>{r_pr}<w:t xml:space=\"preserve\">{escape(text)}</w:t></w:r></w:p>"
        )

    parts = [
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>",
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">',
        "<w:body>",
    ]

    for blk in blocks:
        typ, txt = blk["type"], blk.get("text", "")
        if typ == "heading1":
            parts.append(p("Heading1", txt))
        elif typ == "heading2":
            parts.append(p("Heading2", txt))
        elif typ == "heading3":
            parts.append(p("Heading3", txt))
        elif typ == "bullet":
            parts.append(p(None, f"• {txt}"))
        elif typ == "blank":
            parts.append("<w:p />")
        else:
            parts.append(p(None, txt))

    parts.append("</w:body>")
    parts.append("</w:document>")
    return "".join(parts)


STYLES_XML = """<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>
<w:styles xmlns:w=\"http://schemas.openxmlformats.org/wordprocessingml/2006/main\">
  <w:style w:type=\"paragraph\" w:default=\"1\" w:styleId=\"Normal\">
    <w:name w:val=\"Normal\"/>
    <w:qFormat/>
  </w:style>
  <w:style w:type=\"paragraph\" w:styleId=\"Heading1\">
    <w:name w:val=\"heading 1\"/>
    <w:basedOn w:val=\"Normal\"/>
    <w:next w:val=\"Normal\"/>
    <w:qFormat/>
    <w:pPr><w:outlineLvl w:val=\"0\"/></w:pPr>
  </w:style>
  <w:style w:type=\"paragraph\" w:styleId=\"Heading2\">
    <w:name w:val=\"heading 2\"/>
    <w:basedOn w:val=\"Normal\"/>
    <w:next w:val=\"Normal\"/>
    <w:qFormat/>
    <w:pPr><w:outlineLvl w:val=\"1\"/></w:pPr>
  </w:style>
  <w:style w:type=\"paragraph\" w:styleId=\"Heading3\">
    <w:name w:val=\"heading 3\"/>
    <w:basedOn w:val=\"Normal\"/>
    <w:next w:val=\"Normal\"/>
    <w:qFormat/>
    <w:pPr><w:outlineLvl w:val=\"2\"/></w:pPr>
  </w:style>
</w:styles>
"""

CONTENT_TYPES_XML = """<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>
<Types xmlns=\"http://schemas.openxmlformats.org/package/2006/content-types\">
  <Default Extension=\"rels\" ContentType=\"application/vnd.openxmlformats-package.relationships+xml\"/>
  <Default Extension=\"xml\" ContentType=\"application/xml\"/>
  <Override PartName=\"/word/document.xml\" ContentType=\"application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml\"/>
  <Override PartName=\"/word/styles.xml\" ContentType=\"application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml\"/>
</Types>
"""

RELS_ROOT = """<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>
<Relationships xmlns=\"http://schemas.openxmlformats.org/package/2006/relationships\">
  <Relationship Id=\"rId1\" Type=\"http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument\" Target=\"word/document.xml\"/>
</Relationships>
"""

DOCUMENT_RELS = """<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>
<Relationships xmlns=\"http://schemas.openxmlformats.org/package/2006/relationships\">
  <Relationship Id=\"rId1\" Type=\"http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles\" Target=\"styles.xml\"/>
</Relationships>
"""


def build_docx(md_path: str = MD_PATH, docx_path: str = DOCX_PATH) -> None:
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()
    blocks = parse_markdown(md_text)
    doc_xml = make_document_xml(blocks)

    with zipfile.ZipFile(docx_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", CONTENT_TYPES_XML)
        zf.writestr("_rels/.rels", RELS_ROOT)
        zf.writestr("word/document.xml", doc_xml)
        zf.writestr("word/styles.xml", STYLES_XML)
        zf.writestr("word/_rels/document.xml.rels", DOCUMENT_RELS)
    print(f"DOCX written to: {docx_path}")


if __name__ == "__main__":
    build_docx()
