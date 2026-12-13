#!/usr/bin/env python3
"""Check that public URLs use cannux.ca names only (issue #23).

Scans the public project files (README.md, decisions/, docs/) for URLs
and fails if a project service URL (site, apt archive, mirror, download,
or image) points at a GitHub Pages or GitHub raw-content address instead
of a cannux.ca name.

Rules enforced:
  * No URL in the scanned files may use a GitHub Pages host or a GitHub
    user-content host (see FORBIDDEN_SUFFIXES below).
  * docs/CNAME must contain exactly "cannux.ca".
  * Canonical link, og:url and og:image values in docs/ pages must be
    cannux.ca or a subdomain of it.
  * Absolute image/icon URLs in docs/ pages must be cannux.ca or a
    subdomain of it. Relative image paths are allowed: they are served
    from cannux.ca.
  * Apt archive, mirror, and download URLs must be cannux.ca or a
    subdomain of it. These are recognised by a deb/deb-src source line,
    a package or disk-image file suffix (.deb, .iso, .img, .tar.gz,
    ...), or an apt, mirror, or download path segment.

Out of scope, by design:
  * Links to the repository and its discussions on github.com. The
    project is currently hosted there (see "A note on GitHub" in the
    README); those are source-control links, not site, apt, mirror,
    download, or image service URLs.
  * XML xmlns attributes in SVG files. Those are namespace identifiers
    that are never fetched over the network.
  * LICENSE, which is the unmodified text of the GPL v3.

Usage: python3 scripts/check_public_urls.py [repo-root]
"""

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

FORBIDDEN_SUFFIXES = (
    ".github.io",  # GitHub Pages hosts
    ".githubusercontent.com",  # GitHub raw-content hosts
)
FORBIDDEN_HOSTS = {"raw.github.com"}

CANONICAL_HOST = "cannux.ca"
TEXT_SUFFIXES = {".css", ".html", ".md", ".svg", ".txt"}
PACKAGE_SUFFIXES = (".deb", ".iso", ".img", ".tar.gz", ".tar.xz", ".tar.bz2", ".zip", ".tgz")
SERVICE_PATH_MARKERS = ("/apt/", "/mirror/", "/download")
SERVICE_HOST_LABELS = {"apt", "mirror", "archive", "download", "deb"}

URL_RE = re.compile(r"https?://[^\s<>\"')\]}]+")
PROTOCOL_RELATIVE_RE = re.compile(r"(?:href|src|url\()\s*[=(]\s*[\"']?(//[^\s\"')<>]+)")
XMLNS_RE = re.compile(r"xmlns(?::[A-Za-z0-9_-]+)?\s*=\s*\"[^\"]*\"")


def scrub_xmlns(text):
    """Blank out xmlns attributes, preserving length and newlines."""
    def repl(match):
        return "".join("\n" if c == "\n" else " " for c in match.group(0))
    return XMLNS_RE.sub(repl, text)


def host_of(url):
    return (urlparse(url).hostname or "").lower()


def is_forbidden(host):
    return host in FORBIDDEN_HOSTS or any(
        host == suffix[1:] or host.endswith(suffix)
        for suffix in FORBIDDEN_SUFFIXES
    )


def is_cannux(host):
    return host == CANONICAL_HOST or host.endswith("." + CANONICAL_HOST)


def line_of(text, index):
    return text[:index].count("\n") + 1


def scan_files(root):
    files = [root / "README.md"]
    for base in (root / "decisions", root / "docs"):
        files.extend(
            p for p in sorted(base.rglob("*"))
            if p.is_file() and p.suffix in TEXT_SUFFIXES
        )
    return [p for p in files if p.exists()]


def check(root):
    failures = []
    url_count = 0

    cname = root / "docs" / "CNAME"
    if not cname.exists() or cname.read_text(errors="ignore").strip() != CANONICAL_HOST:
        failures.append(f"docs/CNAME: must contain exactly {CANONICAL_HOST!r}")

    for path in scan_files(root):
        rel = path.relative_to(root)
        raw = path.read_text(errors="ignore")
        text = scrub_xmlns(raw)
        lines = text.splitlines()

        for match in list(URL_RE.finditer(text)) + list(
            PROTOCOL_RELATIVE_RE.finditer(text)
        ):
            url = match.group(1) if match.lastindex else match.group(0)
            url = url.rstrip(".,;:")
            host = host_of(url)
            if not host:
                continue
            url_count += 1
            lineno = line_of(text, match.start())
            if is_forbidden(host):
                failures.append(
                    f"{rel}:{lineno}: "
                    f"forbidden host {host!r} in URL {url!r}"
                )
            parsed_path = urlparse(url).path.lower()
            line_text = lines[lineno - 1] if lineno <= len(lines) else ""
            on_deb_line = bool(
                re.search(r"\bdeb(?:-src)?\b", line_text) and host in line_text
            )
            is_service_url = (
                on_deb_line
                or parsed_path.endswith(PACKAGE_SUFFIXES)
                or any(marker in parsed_path for marker in SERVICE_PATH_MARKERS)
                or host.split(".")[0] in SERVICE_HOST_LABELS
            )
            if is_service_url and not is_cannux(host):
                failures.append(
                    f"{rel}:{lineno}: "
                    f"apt/mirror/download URL must use {CANONICAL_HOST}, got {url!r}"
                )

        if path.suffix != ".html":
            continue

        # Site identity URLs must be cannux.ca names.
        identity_re = re.compile(
            r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"'
            r'|<meta[^>]+property="(?:og:url|og:image)"[^>]+content="([^"]+)"'
        )
        for match in identity_re.finditer(text):
            url = match.group(1) or match.group(2)
            if url.startswith(("http://", "https://", "//")) and not is_cannux(host_of(url)):
                failures.append(
                    f"{rel}:{line_of(text, match.start())}: "
                    f"site URL must use {CANONICAL_HOST}, got {url!r}"
                )

        # Absolute image/icon URLs must be cannux.ca names.
        for match in re.finditer(r"<(img|link)\b[^>]*>", text):
            tag = match.group(0)
            if match.group(1) == "img":
                attr = re.search(r'src="([^"]+)"', tag)
            elif "icon" in tag:
                attr = re.search(r'href="([^"]+)"', tag)
            else:
                continue
            if not attr:
                continue
            url = attr.group(1)
            if url.startswith(("http://", "https://", "//")) and not is_cannux(host_of(url)):
                failures.append(
                    f"{rel}:{line_of(text, match.start())}: "
                    f"image URL must use {CANONICAL_HOST}, got {url!r}"
                )

    return failures, url_count


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    failures, url_count = check(root)
    if failures:
        print("Public URL check FAILED:")
        for failure in failures:
            print(f"  {failure}")
        return 1
    print(
        f"OK: checked {url_count} URLs in public files under {root}. "
        f"No GitHub Pages or raw-content hosts; site URLs use {CANONICAL_HOST}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
