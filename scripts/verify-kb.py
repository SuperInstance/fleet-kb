#!/usr/bin/env python3
# scripts/verify-kb.py -- verify THIS knowledge base's own structure.
#
# WHY THIS EXISTS
# The discarded sibling project in this session shipped a verification report that
# certified two scripts which did not exist (finding F-02 in sessions/2027-01-01/
# 03-findings.md). The cause was mechanical: the report was generated from the
# model's ACCOUNT of its own work instead of from a re-read of the directory.
#
# The fix costs nothing: LIST the directory, then write the report from the listing.
# This script IS that listing, and it is the working example METHOD.md promises.
#
# USAGE:  python3 scripts/verify-kb.py [repo_root]
#
# EXIT:   0 = all checks pass, 1 = at least one check failed.

import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else
                         os.path.join(os.path.dirname(__file__), '..'))

failures = []
checks = 0


def check(label, ok, detail=''):
    global checks
    checks += 1
    print('  %-58s %s%s' % (label, 'PASS' if ok else 'FAIL',
                              ('  ' + detail) if detail and not ok else ''))
    if not ok:
        failures.append(label)


print('fleet-kb verification')
print('root:', ROOT)
print()

# ---- 1. the files that must exist --------------------------------------
print('[1] required files')
REQUIRED = [
    'README.md',
    'METHOD.md',
    'INDEX.md',
    'templates/doc.md',
    'sessions/2027-01-01/00-session-brief.md',
    'sessions/2027-01-01/01-tasklist.md',
    'sessions/2027-01-01/02-architecture.md',
    'sessions/2027-01-01/03-findings.md',
    'sessions/2027-01-01/04-decisions.md',
    'sessions/2027-01-01/05-open-questions.md',
    'sessions/2027-01-01/06-handoff.md',
]
for rel in REQUIRED:
    check(rel, os.path.isfile(os.path.join(ROOT, rel)))

# ---- 2. every document is non-empty and has the right shape ------------
print()
print('[2] documents are non-empty')
for rel in REQUIRED:
    p = os.path.join(ROOT, rel)
    if os.path.isfile(p):
        check(rel + ' non-empty', os.path.getsize(p) > 200,
              '%d bytes' % os.path.getsize(p))

# ---- 3. relative links resolve ----------------------------------------
print()
print('[3] relative markdown links resolve')
LINK = re.compile(r'\[[^\]]*\]\(([^)#][^)]*)\)')
for rel in REQUIRED:
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        continue
    base = os.path.dirname(p)
    with open(p, encoding='utf-8') as f:
        body = f.read()
        # Strip fenced code blocks: an ASCII diagram uses [ ] and ( ) too, and
        # matching those produces false positives (this script found its own).
        body = re.sub(r'```.*?```', '', body, flags=re.S)
        body = re.sub(r'`[^`]*`', '', body)
    for target in LINK.findall(body):
        if target.startswith(('http://', 'https://', 'mailto:')):
            continue
        target = target.split('#')[0]
        if not target:
            continue
        resolved = os.path.normpath(os.path.join(base, target))
        check('%s -> %s' % (rel, target), os.path.exists(resolved),
              'missing ' + resolved)

# ---- 4. every document in the tree is in the INDEX ---------------------
print()
print('[4] every document appears in INDEX.md')
index_path = os.path.join(ROOT, 'INDEX.md')
if os.path.isfile(index_path):
    with open(index_path, encoding='utf-8') as f:
        index_body = f.read()
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, 'sessions')):
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]
        for fn in sorted(filenames):
            if not fn.endswith('.md'):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT)
            check(rel + ' indexed', rel in index_body, 'not mentioned in INDEX.md')

# ---- 5. the evidence directory has receipts ----------------------------
print()
print('[5] evidence receipts')
ev = os.path.join(ROOT, 'evidence')
receipts = []
for dirpath, dirnames, filenames in os.walk(ev):
    dirnames[:] = [d for d in dirnames if not d.startswith('.')]
    for fn in sorted(filenames):
        receipts.append(os.path.relpath(os.path.join(dirpath, fn), ROOT))
check('at least one receipt captured', len(receipts) >= 1,
      'evidence/ is empty')
for rel in receipts:
    p = os.path.join(ROOT, rel)
    head = ''
    with open(p, encoding='utf-8', errors='replace') as f:
        head = f.readline().strip()
    check(rel + ' carries a capture header', head.startswith('# generated'),
          'first line is: ' + head[:60])

# ---- summary -----------------------------------------------------------
print()
print('%d checks, %d failed' % (checks, len(failures)))
if failures:
    print()
    print('FAILED:')
    for f in failures:
        print('  -', f)
    sys.exit(1)
print('all checks pass')
sys.exit(0)
