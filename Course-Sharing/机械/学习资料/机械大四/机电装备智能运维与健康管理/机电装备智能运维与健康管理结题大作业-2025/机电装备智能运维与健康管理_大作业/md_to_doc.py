import argparse
import base64
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_MD_PATH = ROOT / "报告文本v.2.1.0.md"
DEFAULT_OUT_DOC = ROOT / "outputs" / "报告_故障诊断_v2.1.doc"

IMG_PATTERN = re.compile(r"!\[(.*?)\]\((.*?)\)")


def img_to_b64(path: Path) -> str:
    data = path.read_bytes()
    return base64.b64encode(data).decode("ascii")


def md_line_to_html(line: str) -> str:
    # headings
    if line.startswith("### "):
        return f"<h3>{html.escape(line[4:].strip())}</h3>"
    if line.startswith("## "):
        return f"<h2>{html.escape(line[3:].strip())}</h2>"
    if line.startswith("# "):
        return f"<h1>{html.escape(line[2:].strip())}</h1>"

    # images
    def repl(m):
        alt, path = m.group(1), m.group(2)
        img_path = (ROOT / path).resolve()
        if not img_path.exists():
            return f"<p><i>图缺失：{html.escape(path)}</i></p>"
        b64 = img_to_b64(img_path)
        return f"<div><p>{html.escape(alt)}</p><img src='data:image/png;base64,{b64}' style='max-width:760px;'></div>"

    line = IMG_PATTERN.sub(repl, line)
    if line.strip() == "":
        return "<br>"
    return f"<p>{line.strip()}</p>"


def main():
    parser = argparse.ArgumentParser(description="Convert Markdown report to Word-readable HTML .doc")
    parser.add_argument("--md", type=str, default=str(DEFAULT_MD_PATH), help="Input Markdown path")
    parser.add_argument("--out", type=str, default=str(DEFAULT_OUT_DOC), help="Output .doc path")
    args = parser.parse_args()

    md_path = Path(args.md)
    out_doc = Path(args.out)
    out_doc.parent.mkdir(parents=True, exist_ok=True)

    md = md_path.read_text(encoding="utf-8").splitlines()
    html_lines = ["<html><head><meta charset='utf-8'><title>报告v2</title></head><body>"]
    for ln in md:
        html_lines.append(md_line_to_html(ln))
    html_lines.append("</body></html>")
    out_doc.write_text("\n".join(html_lines), encoding="utf-8")
    print(f"Doc written to {out_doc}")


if __name__ == "__main__":
    main()
