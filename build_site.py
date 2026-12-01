"""Extract each activity zip's index.html into site/<slug>/ and build site/index.html from the manifests.

usage: python3 -I build_site.py <folder-with-zips> [--replace <slug> ...]

Pages in site/ may have been edited after extraction (e.g. the accessibility fixes), so an
existing page is never overwritten automatically. sources.json records which zip each page came
from. If a researcher sends an updated zip, the script warns and leaves the page alone; pass
--replace <slug> to take the new zip, then re-apply any local fixes to the new page.
"""
import hashlib
import html
import json
import re
import sys
import zipfile
from pathlib import Path

src = Path(sys.argv[1])
replace = set()
args = sys.argv[2:]
while args:
    if args[0] == "--replace" and len(args) > 1:
        replace.add(args[1]); args = args[2:]
    else:
        raise SystemExit(f"unknown argument: {args[0]}")
out = src / "site"
record_file = src / "sources.json"
record = json.loads(record_file.read_text()) if record_file.exists() else {}
SKIP = {"closed-for-the-holiday.zip"}  # superseded by closed-for-the-holiday-coursera-plugin.zip (v1.1.0)


def slugify(zip_name: str) -> str:
    s = zip_name[:-4].lower()
    s = s.replace(" (1)", "").replace("&", "-and-").replace("$", "")
    s = re.sub(r"[-_](coursera[-_])?(e4e[-_])?plugin$", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


# Researchers asked that the site stay out of search engines. robots.txt can't be used on a
# GitHub Pages project site (it's only read at the domain root), so every page gets this tag.
NOINDEX = b'<meta name="robots" content="noindex, nofollow">'


def add_noindex(page: bytes, source: str) -> bytes:
    if re.search(rb'<meta[^>]+name=["\']?robots', page, re.I):
        raise SystemExit(f"{source}: index.html already has a robots meta tag; check it by hand")
    new, n = re.subn(rb"<head(\s[^>]*)?>", lambda m: m.group(0) + b"\n" + NOINDEX, page, count=1, flags=re.I)
    if n != 1:
        raise SystemExit(f"{source}: no <head> tag found in index.html, can't add noindex")
    return new


# University web standards require an "Accessibility" link to accessibility.uchicago.edu in every
# site's footer. The link goes inside the activity's existing credit footer (after its last
# paragraph, so it inherits the footer's styling); pages without a footer get a minimal one.
# The data attribute marks it so the link is only ever added once.
A11Y_MARK = b"data-e4e-accessibility-link"
A11Y_LINK = (b'<p ' + A11Y_MARK + b'><a href="https://accessibility.uchicago.edu/" target="_blank" '
             b'rel="noopener" style="color:inherit;text-decoration:underline;">Accessibility'
             b'<span style="position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;'
             b'clip:rect(0,0,0,0);white-space:nowrap;border:0;"> (opens in a new tab)</span></a></p>')


# Focus ring in the footer's own text color: the pages' default teal ring is ~2:1 on their maroon footers.
A11Y_STYLE = (b'<style ' + A11Y_MARK + b'>[data-e4e-accessibility-link] a:focus-visible'
              b'{outline:2px solid currentColor;outline-offset:2px;}</style>')


def add_accessibility_link(page: bytes, source: str) -> bytes:
    if A11Y_MARK in page:
        return page
    page, n = re.subn(rb"</head>", A11Y_STYLE + b"\n</head>", page, count=1, flags=re.I)
    if n != 1:
        raise SystemExit(f"{source}: no </head> tag found, can't add the Accessibility footer style")
    footer = re.search(rb"<footer\b[^>]*>(.*?)</footer>", page, re.S | re.I)
    if footer:
        inner_start = footer.start(1)
        last_p = None
        for last_p in re.finditer(rb"</p>", footer.group(1), re.I):
            pass
        at = inner_start + last_p.end() if last_p else footer.end(1)
        return page[:at] + b"\n    " + A11Y_LINK + page[at:]
    new, n = re.subn(rb"</body>", b'<footer style="text-align:center;padding:1rem;">' + A11Y_LINK +
                     b"</footer>\n</body>", page, count=1, flags=re.I)
    if n != 1:
        raise SystemExit(f"{source}: no </body> tag found, can't add the Accessibility footer link")
    return new


out.mkdir(exist_ok=True)
seen_hashes = set()
entries = []
for z in sorted(src.glob("*.zip")):
    if z.name in SKIP:
        continue
    digest = hashlib.md5(z.read_bytes()).hexdigest()
    if digest in seen_hashes:
        continue
    seen_hashes.add(digest)
    slug = slugify(z.name)
    dest = out / slug
    dest.mkdir(exist_ok=True)
    page_file = dest / "index.html"
    known = record.get(slug, {}).get("zip_md5")
    if not page_file.exists() or slug in replace:
        action = "extracted"
    elif known is None:
        action = "kept"  # page predates sources.json; assume it came from this zip
    elif known == digest:
        action = "kept"
    else:
        action = "CHANGED"
    with zipfile.ZipFile(z) as zf:
        if action == "extracted":
            page_file.write_bytes(add_noindex(zf.read("index.html"), z.name))
        if action != "CHANGED":
            current = page_file.read_bytes()
            linked = add_accessibility_link(current, z.name)
            if linked != current:
                page_file.write_bytes(linked)
        if action != "CHANGED":
            record[slug] = {"zip": z.name, "zip_md5": digest}
        # manifest.json is Coursera-only metadata (and includes the maintainer's email), so it's
        # read for the index card but not published.
        m = json.loads(zf.read("manifest.json").decode("utf-8"))
    entries.append({"slug": slug, "name": m.get("name", slug),
                    "description": m.get("description", ""), "version": m.get("version", ""),
                    "source": z.name, "action": action})

entries.sort(key=lambda e: re.sub(r"^the\s+", "", e["name"].lower()))

cards = "\n".join(
    f"""      <li class="card">
        <a href="{html.escape(e['slug'])}/">
          <h2>{html.escape(e['name'])}</h2>
          <p>{html.escape(e['description'])}</p>
          <span class="meta">v{html.escape(e['version'])}</span>
        </a>
      </li>"""
    for e in entries
)

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>Economics for Everyone: Interactive Activities</title>
  <style>
    :root {{
      --bg: #f7f7f5; --fg: #1d1d1f; --muted: #5f6368; --card: #fff;
      --border: #e2e2de; --accent: #800000;
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{ --bg: #17181a; --fg: #ececec; --muted: #a0a4a8; --card: #222326;
              --border: #34363a; --accent: #e07a7a; }}
    }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font: 16px/1.5 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
           background: var(--bg); color: var(--fg); }}
    header, main {{ max-width: 1100px; margin: 0 auto; padding: 0 1.25rem; }}
    header {{ padding-top: 3rem; padding-bottom: 1.5rem; }}
    h1 {{ margin: 0 0 .4rem; font-size: 2rem; }}
    header p {{ margin: 0; color: var(--muted); }}
    ul {{ list-style: none; margin: 0; padding: 0 0 3rem;
          display: grid; gap: 1rem; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); }}
    .card a {{ display: flex; flex-direction: column; height: 100%; padding: 1.25rem;
               background: var(--card); border: 1px solid var(--border); border-radius: 10px;
               color: inherit; text-decoration: none; transition: border-color .15s, transform .15s; }}
    .card a:hover, .card a:focus-visible {{ border-color: var(--accent); transform: translateY(-2px); }}
    .card a:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
    .card h2 {{ margin: 0 0 .5rem; font-size: 1.1rem; color: var(--accent); }}
    .card p {{ margin: 0 0 1rem; color: var(--muted); font-size: .95rem; flex: 1; }}
    .meta {{ font-size: .8rem; color: var(--muted); }}
    footer {{ max-width: 1100px; margin: 0 auto; padding: 1.5rem 1.25rem 2.5rem;
              border-top: 1px solid var(--border); color: var(--muted); font-size: .9rem; }}
    footer a {{ color: var(--accent); }}
    footer a:focus-visible {{ outline: 2px solid currentColor; outline-offset: 2px; }}
    .visually-hidden {{ position: absolute; width: 1px; height: 1px; margin: -1px; overflow: hidden;
                        clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0; }}
  </style>
</head>
<body>
  <header>
    <h1>Economics for Everyone</h1>
    <p>Interactive activities &middot; {len(entries)} available</p>
  </header>
  <main>
    <ul>
{cards}
    </ul>
  </main>
  <footer>
    <p>Economics for Everyone (E4E) at the University of Chicago &middot;
      <a href="https://accessibility.uchicago.edu/" target="_blank" rel="noopener">Accessibility<span class="visually-hidden"> (opens in a new tab)</span></a></p>
  </footer>
</body>
</html>
"""
(out / "index.html").write_text(page, encoding="utf-8")
record_file.write_text(json.dumps(dict(sorted(record.items())), indent=2) + "\n")
for e in entries:
    print(f"{e['action']:9} {e['slug']:40} <- {e['source']}")
changed = [e for e in entries if e["action"] == "CHANGED"]
for e in changed:
    print(f"\nWARNING: {e['source']} differs from the zip site/{e['slug']}/ was built from.\n"
          f"  The page was left unchanged so local edits (accessibility fixes) aren't lost.\n"
          f"  To use the new version: python3 -I build_site.py {sys.argv[1]} --replace {e['slug']}\n"
          f"  then re-apply the fixes (git diff the page against the previous commit).")
unknown = replace - {e["slug"] for e in entries}
if unknown:
    raise SystemExit(f"--replace: no such activity: {', '.join(sorted(unknown))}")
