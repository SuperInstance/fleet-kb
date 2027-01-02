#!/usr/bin/env python3
# Collect the remaining evidence receipts for the fleet-kb evidence directory.
# Raw output only; never edited after capture.
import json
import os
import subprocess
import urllib.parse
import urllib.request

OUT = '/home/caseydigennaro/fleet-kb/evidence/2027-01-01'
UA = 'superinstance-fleet/1.0 (casey)'


def hdr(name):
    return '# generated 2027-01-01 by the evidence collector\n\n'


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, ''
    except Exception as e:
        return -1, str(e)


def npm_registry():
    names = ['@superinstance/erised-exocortex', '@superinstance/exoj', '@superinstance/jev-garden',
             'erised-exocortex', 'exoj', 'jev-garden']
    lines = []
    for n in names:
        enc = urllib.parse.quote(n, safe='')
        code, body = fetch('https://registry.npmjs.org/' + enc)
        if code != 200:
            lines.append('%s|NOT FOUND (HTTP %s)' % (n, code))
            continue
        d = json.loads(body)
        vers = sorted((d.get('versions') or {}).keys())
        latest = (d.get('dist-tags') or {}).get('latest', '')
        shasum = ''
        if latest and latest in (d.get('versions') or {}):
            shasum = ((d['versions'][latest].get('dist') or {}).get('shasum') or '')
        lines.append('%s|versions=%s|latest=%s|sha1=%s' % (n, ','.join(vers) or '-', latest or '-', shasum or '-'))
    with open(os.path.join(OUT, 'npm-registry.txt'), 'w') as f:
        f.write(hdr('npm') + '\n'.join(lines) + '\n')
    return len(lines)


def gems():
    names = ['flux-asm', 'fleet-tape', 'receipt-rail', 'jcs-rb', 'flux-conformance', 'qroom-client']
    lines = []
    for n in names:
        code, body = fetch('https://rubygems.org/api/v1/versions/%s.json' % n)
        if code != 200:
            lines.append('%s|NOT FOUND (HTTP %s)' % (n, code))
            continue
        d = json.loads(body)
        for v in d:
            lines.append('%s|%s|%s|%s' % (n, v.get('number'), v.get('sha'), v.get('created_at')))
    with open(os.path.join(OUT, 'gems-published.txt'), 'w') as f:
        f.write(hdr('gems') + '\n'.join(lines) + '\n')
    return len(lines)


def pages():
    p = subprocess.run(['python3', '/tmp/verify-pages.py', 'https://qroom-zoo.pages.dev'],
                     capture_output=True, text=True)
    body = p.stdout + p.stderr
    with open(os.path.join(OUT, 'qroom-pages-receipts.txt'), 'w') as f:
        f.write(hdr('pages') + body)
    return 'exit=%d' % p.returncode


def models():
    out = []
    for cmd in (['ollama', 'ps'], ['ollama', 'list'], ['pi', '--version']):
        p = subprocess.run(cmd, capture_output=True, text=True)
        out.append('$ ' + ' '.join(cmd))
        out.append((p.stdout + p.stderr).rstrip())
        out.append('')
    out.append('$ for p in 8001 8003 8005 11434; do curl ... ; done')
    for port in (8001, 8003, 8005, 11434):
        p = subprocess.run(['curl', '-s', '-m', '3', '-o', '/dev/null', '-w', '%{http_code}',
                            'http://127.0.0.1:%d/v1/models' % port], capture_output=True, text=True)
        out.append(':%d -> %s' % (port, p.stdout.strip() or 'down'))
    with open(os.path.join(OUT, 'model-inventory.txt'), 'w') as f:
        f.write(hdr('models') + '\n'.join(out) + '\n')
    return len(out)


def cihealth():
    src = '/tmp/ci-health.txt'
    dst = os.path.join(OUT, 'ci-health.txt')
    if os.path.isfile(src):
        data = open(src).read()
        with open(dst, 'w') as f:
            f.write(hdr('ci') + data)
        return 'copied %d lines' % data.count(chr(10))
    with open(dst, 'w') as f:
        f.write(hdr('ci') + 'NOT PRESENT - the sweep output lived in /tmp and is gone.\n')
    return 'absent'


print('npm registry rows :', npm_registry())
print('gem rows          :', gems())
print('qroom pages       :', pages())
print('model lines       :', models())
print('ci health         :', cihealth())
