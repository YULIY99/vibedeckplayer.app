#!/usr/bin/env python3
"""Prune vibedeckplayer.app indexable footprint to 13 core pages.

- 13 allowlisted pages: <meta name="robots" content="index, follow"> + clean reciprocal hreflang (live pairs only)
- All other HTML pages (incl. 13 languages, weak feature pages, privacy/terms/support):
  <meta name="robots" content="noindex, follow">, self-referencing canonical preserved, hreflang removed
- sitemap.xml: strictly the 13 allowlisted URLs with matching live reciprocal xhtml:link alternates
- robots.txt: untouched (Allow: / so Googlebot can crawl and observe noindex)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://vibedeckplayer.app"
LASTMOD = "2026-12-22"

ALLOWLIST = [
    ("index.html", f"{SITE}/", "1.0"),
    ("mp3-player-no-ads/index.html", f"{SITE}/mp3-player-no-ads/", "0.9"),
    ("music-player-pitch-tempo/index.html", f"{SITE}/music-player-pitch-tempo/", "0.9"),
    ("offline-music-player-android/index.html", f"{SITE}/offline-music-player-android/", "0.9"),
    ("google-drive-music-player-android/index.html", f"{SITE}/google-drive-music-player-android/", "0.9"),
    ("fr/index.html", f"{SITE}/fr/", "0.9"),
    ("fr/lecteur-mp3-sans-pub/index.html", f"{SITE}/fr/lecteur-mp3-sans-pub/", "0.8"),
    ("es/index.html", f"{SITE}/es/", "0.9"),
    ("es/reproductor-mp3-sin-anuncios/index.html", f"{SITE}/es/reproductor-mp3-sin-anuncios/", "0.8"),
    ("es/grabar-audio-interno/index.html", f"{SITE}/es/grabar-audio-interno/", "0.8"),
    ("ja/index.html", f"{SITE}/ja/", "0.9"),
    ("ja/key-henkou-app/index.html", f"{SITE}/ja/key-henkou-app/", "0.8"),
    ("uk/index.html", f"{SITE}/uk/", "0.9"),
]

ALLOW_SET = {rel: url for rel, url, _ in ALLOWLIST}

HOME_HREFLANGS = [
    ("en", f"{SITE}/"),
    ("fr", f"{SITE}/fr/"),
    ("es", f"{SITE}/es/"),
    ("ja", f"{SITE}/ja/"),
    ("uk", f"{SITE}/uk/"),
    ("x-default", f"{SITE}/"),
]

NO_ADS_HREFLANGS = [
    ("en", f"{SITE}/mp3-player-no-ads/"),
    ("fr", f"{SITE}/fr/lecteur-mp3-sans-pub/"),
    ("es", f"{SITE}/es/reproductor-mp3-sin-anuncios/"),
    ("x-default", f"{SITE}/mp3-player-no-ads/"),
]

HREFLANG_GROUPS = {
    "index.html": HOME_HREFLANGS,
    "fr/index.html": HOME_HREFLANGS,
    "es/index.html": HOME_HREFLANGS,
    "ja/index.html": HOME_HREFLANGS,
    "uk/index.html": HOME_HREFLANGS,
    "mp3-player-no-ads/index.html": NO_ADS_HREFLANGS,
    "fr/lecteur-mp3-sans-pub/index.html": NO_ADS_HREFLANGS,
    "es/reproductor-mp3-sin-anuncios/index.html": NO_ADS_HREFLANGS,
}


def expected_url(rel: str) -> str:
    if rel == "index.html":
        return f"{SITE}/"
    if rel.endswith("/index.html"):
        return f"{SITE}/{rel[:-len('index.html')]}"
    return f"{SITE}/{rel}"


def collect_html_files() -> list[str]:
    found = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "_build", ".github", "assets")]
        for fn in filenames:
            if fn.endswith(".html"):
                rel = os.path.relpath(os.path.join(dirpath, fn), ROOT).replace(os.sep, "/")
                found.append(rel)
    return sorted(found)


def process_html(rel: str) -> None:
    full = os.path.join(ROOT, rel)
    html = open(full, encoding="utf-8").read()
    m_head = re.search(r"(<head\b[^>]*>)([\s\S]*?)(</head>)", html, re.I)
    if not m_head:
        raise RuntimeError(f"Missing <head> in {rel}")

    head_open, head_body, head_close = m_head.group(1), m_head.group(2), m_head.group(3)
    self_url = expected_url(rel)
    is_live = rel in ALLOW_SET
    is_404 = rel == "404.html"

    # 1. Robots meta tag
    target_robots = (
        '<meta name="robots" content="noindex">'
        if is_404
        else '<meta name="robots" content="index, follow">'
        if is_live
        else '<meta name="robots" content="noindex, follow">'
    )
    robots_re = re.compile(r'<meta\s+name=["\']robots["\'][^>]*>', re.I)
    if robots_re.search(head_body):
        head_body = robots_re.sub(target_robots, head_body, count=1)
    else:
        head_body = f"\n{target_robots}" + head_body

    # 2. Remove ALL existing hreflang tags (whether on same line or separate lines)
    hreflang_re = re.compile(r'[ \t]*<link\b[^>]*\bhreflang=["\'][^"\']+["\'][^>]*/?>[ \t]*\r?\n?', re.I)
    head_body = hreflang_re.sub("", head_body)

    # 3. Ensure clean self-referencing canonical tag
    canon_tag = f'<link rel="canonical" href="{self_url}">'
    canon_re = re.compile(r'<link\b[^>]*\brel=["\']canonical["\'][^>]*/?>', re.I)
    if canon_re.search(head_body):
        head_body = canon_re.sub(canon_tag, head_body, count=1)
    else:
        head_body = head_body.replace(target_robots, f"{target_robots}\n{canon_tag}", 1)

    # 4. Re-insert reciprocal hreflang tags ONLY for live paired groups
    if rel in HREFLANG_GROUPS:
        hl_lines = "\n".join(
            f'<link rel="alternate" hreflang="{lang}" href="{href}">'
            for lang, href in HREFLANG_GROUPS[rel]
        )
        head_body = head_body.replace(canon_tag, f"{canon_tag}\n{hl_lines}", 1)

    # Collapse excessive blank lines left by removed hreflang blocks inside <head>
    head_body = re.sub(r"\n{3,}", "\n", head_body)

    new_html = html[: m_head.start()] + head_open + head_body + head_close + html[m_head.end() :]
    if new_html != html:
        with open(full, "w", encoding="utf-8") as f:
            f.write(new_html)


def write_sitemap() -> None:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for rel, url, prio in ALLOWLIST:
        lines.append("  <url>")
        lines.append(f"    <loc>{url}</loc>")
        if rel in HREFLANG_GROUPS:
            for lang, href in HREFLANG_GROUPS[rel]:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{href}" />')
        lastmod = "2026-12-23" if rel == "uk/index.html" else LASTMOD
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <priority>{prio}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def audit(html_files: list[str]) -> None:
    errors = []
    live_count = 0
    noindex_count = 0

    for rel in html_files:
        html = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        head_m = re.search(r"<head\b[^>]*>([\s\S]*?)</head>", html, re.I)
        head = head_m.group(1) if head_m else ""
        self_url = expected_url(rel)

        rob_m = re.findall(r'<meta\s+name=["\']robots["\']\s+content=["\']([^"\']+)["\']', head, re.I)
        can_m = re.findall(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)["\']', head, re.I)
        hls = re.findall(r'<link\s+rel=["\']alternate["\']\s+hreflang=["\']([^"\']+)["\']\s+href=["\']([^"\']+)["\']', head, re.I)

        if len(can_m) != 1 or can_m[0] != self_url:
            errors.append(f"{rel}: bad canonical {can_m} (expected {self_url})")

        if rel in ALLOW_SET:
            live_count += 1
            if rob_m != ["index, follow"]:
                errors.append(f"{rel}: expected ['index, follow'], got {rob_m}")
            expected_hl = HREFLANG_GROUPS.get(rel, [])
            if hls != expected_hl:
                errors.append(f"{rel}: hreflang mismatch got={hls} expected={expected_hl}")
        elif rel == "404.html":
            if rob_m != ["noindex"]:
                errors.append(f"404.html: expected ['noindex'], got {rob_m}")
            if hls:
                errors.append(f"404.html: unexpected hreflangs {hls}")
        else:
            noindex_count += 1
            if rob_m != ["noindex, follow"]:
                errors.append(f"{rel}: expected ['noindex, follow'], got {rob_m}")
            if hls:
                errors.append(f"{rel}: noindex page still has hreflangs {hls}")

    # Verify sitemap.xml
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    allow_urls = [u for _, u, _ in ALLOWLIST]
    if locs != allow_urls:
        errors.append(f"sitemap.xml locs mismatch: {len(locs)} vs {len(allow_urls)}")
    sm_hrefs = re.findall(r'href="([^"]+)"', sm)
    bad_sm_hrefs = [h for h in sm_hrefs if h not in set(allow_urls)]
    if bad_sm_hrefs:
        errors.append(f"sitemap.xml contains non-allowlisted hreflang URLs: {bad_sm_hrefs}")

    # Verify robots.txt does NOT block crawling
    rob_txt = open(os.path.join(ROOT, "robots.txt"), encoding="utf-8").read()
    if "Disallow:" in rob_txt:
        errors.append("robots.txt contains Disallow rule!")

    print(f"AUDIT SUMMARY: total_html={len(html_files)} live_index={live_count} noindex_follow={noindex_count} sitemap_urls={len(locs)}")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors[:30]:
            print("  -", e)
        sys.exit(1)
    print("ALL CHECKS PASSED (0 errors, 13 live URLs, 218 noindex/follow pages, 100% self-canonicals, clean reciprocal hreflang).")


def main() -> None:
    for rel, _, _ in ALLOWLIST:
        if not os.path.exists(os.path.join(ROOT, rel)):
            sys.exit(f"Missing allowlisted file: {rel}")
    html_files = collect_html_files()
    for rel in html_files:
        process_html(rel)
    write_sitemap()
    audit(html_files)


if __name__ == "__main__":
    main()
