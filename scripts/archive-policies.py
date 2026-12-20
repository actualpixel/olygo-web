#!/usr/bin/env python3
"""Create approved immutable HTML snapshots; never overwrite a published version."""
import argparse
from datetime import date
import hashlib
import json
import os
import tempfile
from pathlib import Path
import re
from urllib.parse import urlsplit, urlunsplit

DOCUMENTS = {"terms", "privacy", "community-guidelines", "child-safety", "safety", "grievance", "delete-account"}
VERSION = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}\Z")
SITE = "https://olygo.in"
ATTR = re.compile(r'(\b(?:href|src)\s*=\s*)(["\'])([^"\']*)\2', re.IGNORECASE)


def archive_path(document, version):
    if document not in DOCUMENTS or not isinstance(version, str) or not VERSION.fullmatch(version):
        raise ValueError("Invalid document or version")
    return f"policies/{document}/{version}.html"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify_archive(root, ledger):
    for path, entry in ledger.items():
        expected = archive_path(entry["document"], entry["version"])
        if path != expected or digest((root / path).read_bytes()) != entry["contentSha256"]:
            raise ValueError(f"Archived document changed: {path}")
    actual = {str(p.relative_to(root)) for p in (root / "policies").glob("*/*.html")}
    if actual != set(ledger):
        raise ValueError("Archive files and version ledger disagree")


def snapshot(source, path, links, effective_date):
    # Only approved source pages with explicit effective dates may enter the archive.
    if re.search(r'class\s*=\s*["\'][^"\']*\b(?:todo|draft-note)\b', source, re.I):
        raise ValueError("Source still contains draft or approval markers")
    if f"Effective date: {effective_date}" not in source:
        raise ValueError("Source must display the approved effective date as YYYY-MM-DD")

    def rewrite(match):
        prefix, quote, value = match.groups()
        url = urlsplit(value)
        if not url.path or url.scheme or url.netloc or value.startswith("#"):
            return match[0]
        relative = url.path.removeprefix("./").lstrip("/")
        target = links.get(relative, "/" + relative)
        return prefix + quote + urlunsplit(("", "", target, url.query, url.fragment)) + quote

    canonical = SITE + "/" + path
    text = ATTR.sub(rewrite, source)
    text, count = re.subn(r'(<link\s+rel="canonical"\s+href=")[^"]+("\s*>)',
                          lambda m: m[1] + canonical + m[2], text)
    if count != 1:
        raise ValueError("Expected one canonical URL")
    text = re.sub(r'(<meta\s+property="og:url"\s+content=")[^"]+("\s*>)',
                  lambda m: m[1] + canonical + m[2], text)
    return text.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--plan", type=Path, help="Owner-approved version plan JSON")
    parser.add_argument("--check", action="store_true", help="Verify existing immutable files")
    args = parser.parse_args()
    root = args.site_root.resolve()
    ledger_file = root / "policies/versions.json"
    if args.check:
        ledger = json.loads(ledger_file.read_text())
        verify_archive(root, ledger)
        print(f"Verified {len(ledger)} archived versions")
        return
    if not args.plan:
        parser.error("--plan is required to create snapshots")
    lock = root / "policies/.archive.lock"
    with lock.open("x"):
        pass
    try:
        publish_plan(root, ledger_file, json.loads(args.plan.read_text()))
    finally:
        lock.unlink()


def publish_plan(root, ledger_file, plan):
    ledger = json.loads(ledger_file.read_text())
    verify_archive(root, ledger)
    versions, publish = plan["versions"], plan["publish"]
    if not publish or len(set(publish)) != len(publish) or not set(publish).issubset(versions):
        raise ValueError("publish must name unique documents in versions")
    paths = {document: archive_path(document, info["version"]) for document, info in versions.items()}
    links = {f"{document}.html": "/" + path for document, path in paths.items()}
    prepared = {}
    for document, info in versions.items():
        effective = info["effectiveDate"]
        if date.fromisoformat(effective).isoformat() != effective:
            raise ValueError("Effective date must be YYYY-MM-DD")
        path = paths[document]
        if document not in publish:
            if path not in ledger or ledger[path]["effectiveDate"] != effective:
                raise ValueError(f"Referenced version is not in archive: {path}")
            continue
        if path in ledger or (root / path).exists():
            raise ValueError(f"Refusing to overwrite {path}")
        data = snapshot((root / f"{document}.html").read_text(), path, links, effective)
        prepared[path] = (data, {"document": document, "version": info["version"],
                                 "effectiveDate": effective, "contentSha256": digest(data)})
    # All snapshots are validated before writes. Exclusive creation and a publication lock
    # prevent another process from replacing files or racing the ledger update.
    created = []
    temporary_ledger = None
    try:
        for path, (data, entry) in prepared.items():
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as handle:
                created.append(target)
                handle.write(data)
            ledger[path] = entry
        with tempfile.NamedTemporaryFile(mode="w", dir=ledger_file.parent, delete=False) as handle:
            temporary_ledger = Path(handle.name)
            handle.write(json.dumps(ledger, indent=2, sort_keys=True) + "\n")
        os.replace(temporary_ledger, ledger_file)
    except (OSError, ValueError):
        for target in created:
            target.unlink(missing_ok=True)
        if temporary_ledger is not None:
            temporary_ledger.unlink(missing_ok=True)
        raise
    verify_archive(root, ledger)
    print(f"Created {len(prepared)} new archive files")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise SystemExit(str(exc)) from exc
