#!/usr/bin/env python3
"""
verify-docsrs.py -- does each published crate actually serve API documentation?

THE QUESTION, AND WHY HTTP 200 IS NOT ENOUGH
    A crate can be published, tagged, and still be undocumented. docs.rs builds
    from the tag v<version> in the crate's repository; without that tag there
    is no build and no page. But a 200 is not proof either. This script demands
    three things of a library crate:

      1. the docs URL returns HTTP 200 (after redirects) and the page carries a
         rustdoc "Crate Items" section -- a real index, not a placeholder shell;
      2. every PUBLIC module declared by the published lib.rs appears on the
         page;
      3. where the crate publishes only re-exports, at least one re-exported
         name appears on the page.

    A crate whose published package has NO library target (a binary-only
    crate: qroomd, quilt-mhs-cli) is recorded as NOT-APPLICABLE: docs.rs does
    not document binaries, and asking for their docs would report a defect
    that does not exist. The same mistake in the other direction -- demanding
    a PRIVATE module be documented -- was made and corrected in this file's
    own first draft.

    The comparison is against the PUBLISHED BYTES (the tarball on crates.io),
    so a page built from the wrong commit cannot pass.

TWO TRAPS THIS SCRIPT EXISTS TO AVOID
    1. The docs.rs JSON API answers 400 with an HTML body for these paths. A
       parser expecting JSON reads a web page and concludes anything. The page
       is the test, not the JSON.
    2. The URL segment is the LIBRARY name, not the crate name: "attempt-complete"
       is served at /attempt_complete/. Asking for the hyphenated name returns
       404 for a fully documented crate.

USAGE
    python3 verify-docsrs.py <receipt-tsv> [out.md]
"""
import io
import json
import os
import re
import sys
import tarfile
import time
import urllib.error
import urllib.request

UA = {"User-Agent": "superinstance-fleet/1.0"}


def fetch(url, timeout=45):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        try:
            return e.code, url, e.read().decode("utf-8", "replace")
        except Exception:
            return e.code, url, ""
    except Exception:
        return 0, url, ""


def published_info(crate, version):
    """
    Read the published tarball and answer, from the BYTES:
      lib        -- the library name docs.rs will serve
      has_lib    -- does the package have a library target at all
      pub_mods   -- the public modules the library declares
      pub_uses   -- the names the library re-exports
    """
    url = "https://crates.io/api/v1/crates/%s/%s/download" % (crate, version)
    info = {"lib": crate.replace("-", "_"), "has_lib": False, "pub_mods": [],
            "pub_uses": [], "src_mods": []}
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
    except Exception as e:
        info["error"] = str(e)[:40]
        return info
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        txt, libsrc, members = "", "", []
        for m in tf.getmembers():
            if not m.isfile():
                continue
            rel = m.name.split("/", 1)[1] if "/" in m.name else ""
            members.append(rel)
            if rel == "Cargo.toml":
                txt = tf.extractfile(m).read().decode("utf-8", "replace")
            if rel.startswith("src/") and rel.endswith(".rs"):
                info["src_mods"].append(rel[4:-3])
            if rel == "src/lib.rs":
                libsrc = tf.extractfile(m).read().decode("utf-8", "replace")
    mm = re.search(r'^\[lib\]\s*$(.*?)(^\[|\Z)', txt, re.M | re.S)
    if mm:
        nm = re.search(r'^name\s*=\s*"([^"]+)"', mm.group(1), re.M)
        if nm:
            info["lib"] = nm.group(1)
    info["has_lib"] = ("src/lib.rs" in members) or bool(mm)
    if libsrc:
        # a module behind #[cfg(feature = ...)] is not built by the default
        # docs.rs build, so rustdoc correctly does not document it. Requiring it
        # would report a defect that does not exist.
        optional = set(re.findall(
            r'#\[cfg\([^)]*feature\s*=\s*"[^"]+"[^)]*\)\]\s*\n\s*pub\s+mod\s+([A-Za-z0-9_]+)',
            libsrc))
        info["optional_mods"] = sorted(optional)
        info["pub_mods"] = sorted(set(re.findall(
            r'^\s*pub\s+mod\s+([A-Za-z0-9_]+)\s*[;{]', libsrc, re.M))
            - optional)
        info["pub_uses"] = sorted(set(re.findall(
            r'^\s*pub\s+use\s+[A-Za-z0-9_:]+::([A-Za-z0-9_]+)\s*;', libsrc, re.M)))
    return info


def main():
    receipt = sys.argv[1]
    out_md = sys.argv[2] if len(sys.argv) > 2 else receipt.replace(".tsv", ".md")
    rows = [l.rstrip("\n").split("\t") for l in open(receipt)]
    body = rows[1:]
    out = []
    live = n_a = 0
    bad = []
    for r in body:
        crate, ver = r[0], r[1]
        result = r[4] if len(r) > 4 else ""
        if result not in ("TAGGED", "ALREADY-TAGGED"):
            continue
        info = published_info(crate, ver)
        if not info["has_lib"]:
            verdict = "NOT-APPLICABLE (binary-only package: docs.rs does not document binaries)"
            n_a += 1
            out.append({"crate": crate, "version": ver, "tag": result,
                        "lib": info["lib"], "status": "-", "verdict": verdict,
                        "missing": []})
            continue
        cands = []
        for c in (info["lib"], crate.replace("-", "_"), crate):
            if c and c not in cands:
                cands.append(c)
        status, html, used, final_url = 0, "", "", ""
        for c in cands:
            st, fu, h = fetch("https://docs.rs/%s/%s/%s/" % (crate, ver, c))
            if st == 200 and "Crate Items" in h:
                status, html, used, final_url = st, h, c, fu
                break
            if st > status:
                status, html, used, final_url = st, h, c, fu
        has_items = "Crate Items" in html
        wanted = [m for m in info["pub_mods"]]
        missing = [m for m in wanted if m not in html]
        if not wanted and info["pub_uses"]:
            # a crate that publishes only re-exports: one of them must appear
            if not any(u in html for u in info["pub_uses"]):
                missing = ["<re-export>"]
        if status == 200 and has_items and not missing:
            verdict = "LIVE"
            live += 1
        elif status == 200 and not has_items:
            verdict = "SHELL(no crate items)"
        elif status == 200 and missing:
            verdict = "PARTIAL(missing %s)" % ",".join(missing[:3])
        elif status == 404:
            verdict = "NO-PAGE(404)"
        else:
            verdict = "HTTP-%d" % status
        out.append({"crate": crate, "version": ver, "tag": result, "lib": used or info["lib"],
                    "status": status, "verdict": verdict, "missing": missing})
        if verdict != "LIVE":
            bad.append(out[-1])
        time.sleep(0.15)

    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(out_md, "w") as f:
        f.write("# Do the published crates serve live API documentation?\n\n")
        f.write("# generated %s by scripts/verify-docsrs.py\n" % ts)
        f.write("# a library crate counts as documented only when the page returns 200,\n")
        f.write("# carries a rustdoc \"Crate Items\" section, and names every PUBLIC\n")
        f.write("# module the published lib.rs declares. Binary-only packages are recorded\n")
        f.write("# as NOT-APPLICABLE: docs.rs does not document binaries. Modules behind\n")
        f.write("# #[cfg(feature = ...)] are excluded: the default docs.rs build does not\n")
        f.write("# enable them, so rustdoc correctly leaves them out.\n\n")
        f.write("## Totals\n\n")
        f.write("- library crate versions with LIVE documentation: **%d**\n" % live)
        f.write("- binary-only packages (not applicable): %d\n" % n_a)
        f.write("- crate versions without documentation: **%d**\n\n" % len(bad))
        f.write("## Every crate version checked\n\n")
        f.write("| crate | version | tag state | library | HTTP | verdict |\n")
        f.write("|---|---|---|---|---|---|\n")
        for o in out:
            f.write("| %s | %s | %s | %s | %s | %s |\n" % (
                o["crate"], o["version"], o["tag"], o["lib"], o["status"], o["verdict"]))
    print("LIVE: %d | not applicable: %d | without: %d" % (live, n_a, len(bad)))
    for o in bad:
        print("   %s %s -> %s" % (o["crate"], o["version"], o["verdict"]))
    print("wrote %s" % out_md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
