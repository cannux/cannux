#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build docs/audit/status.json, the data behind cannux.ca/audit/, from the audit ledger.

Every entry is checked with cannux-ledger exactly as the cannux-audit CI does, so the page only
ever counts valid, signed reviews. Run by the Pages workflow on each deploy:

    python3 scripts/build_audit_status.py --audit ../cannux-audit --tool ../cannux-ledger \
        --out docs/audit/status.json
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

TIERS = ["tier-0", "tier-1", "tier-2", "tier-3", "tier-4"]
STATUSES = ["reviewed", "concern", "fail", "scanned"]


def git_head(repo: Path) -> str | None:
    r = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip() or None if r.returncode == 0 else None


def build(audit: Path, tool: Path) -> dict:
    sys.path.insert(0, str(tool))
    from cannux_ledger import __version__
    from cannux_ledger import entry as E
    from cannux_ledger import ledger as L

    allowed = audit / "reviewers" / "allowed_signers"
    results = L.verify_all(audit, allowed)
    index = L.StatusIndex(results)
    valid = [r.entry for r in results if r.ok and r.entry]

    # Every distinct reviewed file content (package, path, sha256) and its status (SPEC.md section 7).
    files = {(e["package"], e["path"], e.sha256): e["tier"] for e in index.entries}
    file_status = {k: index.status(*k) for k in files}

    tiers = {t: {"packages": 0, "entries": 0, "files": {s: 0 for s in STATUSES}} for t in TIERS}
    packages: dict[str, dict] = defaultdict(lambda: {
        "tier": None, "versions": set(), "entries": 0, "files": Counter(), "reviewers": set(),
    })
    for e in valid:
        p = packages[e["package"]]
        p["tier"] = e["tier"]
        p["versions"].add(e["version"])
        p["entries"] += 1
        p["reviewers"].add(e["reviewer"])
        tiers[e["tier"]]["entries"] += 1
    for (pkg, _path, _sha), tier in files.items():
        st = file_status[(pkg, _path, _sha)]
        if st in STATUSES:
            packages[pkg]["files"][st] += 1
            tiers[tier]["files"][st] += 1
    for name, p in packages.items():
        tiers[p["tier"]]["packages"] += 1

    recent = sorted(valid, key=lambda e: (e["date"], e.name), reverse=True)[:10]

    return {
        "generated": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
        "format": E.FORMAT,
        "tool_version": __version__,
        "ledger_commit": git_head(audit),
        "entries": {"total": len(results), "valid": len(valid), "invalid": len(results) - len(valid)},
        "reviewers": len({e["reviewer"] for e in valid}),
        "tiers": tiers,
        "packages": [
            {
                "package": name,
                "tier": p["tier"],
                "versions": sorted(p["versions"]),
                "entries": p["entries"],
                "reviewers": len(p["reviewers"]),
                "files": {s: p["files"].get(s, 0) for s in STATUSES},
            }
            for name, p in sorted(packages.items(), key=lambda kv: (kv[1]["tier"], kv[0]))
        ],
        "recent": [
            {k: e[k] for k in ("date", "package", "version", "path", "verdict", "scope", "reviewer")}
            for e in recent
        ],
        # Percentages of each package's files need the unpacked sources from the Canadian mirror
        # (Phase 4). Until then the page reports counts of reviewed files only.
        "coverage_available": False,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--audit", required=True, help="checkout of cannux/cannux-audit")
    ap.add_argument("--tool", required=True, help="checkout of cannux/cannux-ledger")
    ap.add_argument("--out", required=True, help="where to write status.json")
    args = ap.parse_args()
    data = build(Path(args.audit), Path(args.tool))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    e = data["entries"]
    print(f"Wrote {out}: {e['valid']} valid entries ({e['invalid']} invalid ignored), "
          f"{data['reviewers']} reviewers, {len(data['packages'])} packages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
