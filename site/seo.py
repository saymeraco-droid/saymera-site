import re, pathlib
p = pathlib.Path("_site/index.html")
if p.exists():
    s = p.read_text(encoding="utf-8")
    head = pathlib.Path("site/seo-head.html").read_text(encoding="utf-8").strip()
    if "og:title" not in s:
        s = re.sub(r'<meta name="description"[^>]*>\n?', "", s)
        s = s.replace("</title>", "</title>\n" + head, 1)
        p.write_text(s, encoding="utf-8")
        print("SEO tags added")
