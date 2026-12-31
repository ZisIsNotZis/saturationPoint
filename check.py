#!/usr/bin/env python3
"""校验公开阅读页与随页 EPUB 是否一致可读（只用标准库）。"""
import hashlib
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EPUB = ROOT / "book" / "饱和点-校读版-v2.epub"
PAGE = ROOT / "index.html"
CHAPTERS = 644
VOLUMES = 15

failures: list[str] = []


def check(condition: bool, message: str) -> None:
    if not condition:
        failures.append(message)


def main() -> int:
    raw = EPUB.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    page = PAGE.read_text(encoding="utf-8")

    check(digest in page, "index.html 中的 SHA-256 与随页 EPUB 不一致")
    check("connect-src 'self'" in page, "阅读页 CSP 未放开同源读取 EPUB")
    check("http://" not in page and "https://" not in page, "阅读页引用了外部地址")
    check("EPUB_URL='book/'+encodeURIComponent('饱和点-校读版-v2.epub')" in page, "阅读页取书路径不对")

    with zipfile.ZipFile(EPUB) as z:
        infos = z.infolist()
        names = z.namelist()
        check(infos[0].filename == "mimetype" and infos[0].compress_type == 0, "mimetype 不是首项或未存储")
        check(z.read("mimetype") == b"application/epub+zip", "mimetype 内容不对")
        chapters = [n for n in names if re.fullmatch(r"text/c\d{3}\.xhtml", n)]
        check(len(chapters) == CHAPTERS, f"章节文件数 {len(chapters)} != {CHAPTERS}")

        nav = z.read("nav.xhtml").decode("utf-8")
        check(len(re.findall(r'<a href="text/c\d{3}\.xhtml">', nav)) == CHAPTERS, "目录链接数不是 644")
        check(len(re.findall(r"<span>", nav)) == VOLUMES, "目录卷组数不是 15")

        opf = z.read("package.opf").decode("utf-8")
        check(len(re.findall(r"<itemref\b", opf)) == CHAPTERS, "书脊条目数不是 644")

        empty = []
        for n in sorted(chapters):
            body = re.sub(r"<[^>]+>", "", z.read(n).decode("utf-8"))
            if len(body.strip()) < 120:
                empty.append(n)
        check(not empty, f"疑似空章：{empty[:5]}")

    # 阅读页把所有正文段落放进 <p>，首章要有足够段落
    with zipfile.ZipFile(EPUB) as z:
        first = z.read("text/c001.xhtml").decode("utf-8")
    check(len(re.findall(r"<p[ >]", first)) >= 20, "首章段落过少，阅读页可能空白")
    check("<main>" in first and "</main>" in first, "章节正文不在 <main> 内")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    check("zisisnotzis.github.io/saturationPoint" in readme, "README 未给在线阅读地址")
    check("index.html" in readme and "book/" in readme, "README 未指向阅读页或 EPUB")
    for rel in ("LICENSE", "CHANGELOG.md", "CONTRIBUTING.md"):
        check((ROOT / rel).exists(), f"缺少 {rel}")

    if failures:
        print("失败：", *failures, sep="\n  ")
        return 1
    print(f"通过：EPUB {digest[:12]}，15 卷 {CHAPTERS} 章，阅读页与随页文件一致。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
