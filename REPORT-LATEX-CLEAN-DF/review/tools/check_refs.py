import re, glob, os, sys
os.chdir(sys.argv[1])
BS = chr(92)
bib = open('references.bib', encoding='utf-8').read()
keys = set(re.findall(r'@\w+\{([^,]+),', bib))
texs = glob.glob('chapters/*.tex') + ['main.tex']
src = {f: open(f, encoding='utf-8').read() for f in texs}
labels = set()
for s in src.values():
    labels |= set(re.findall(re.escape(BS + 'label{') + r'([^}]+)\}', s))
for f, s in src.items():
    body = '\n'.join(l for l in s.split('\n') if not l.lstrip().startswith('%'))
    for c in re.findall(re.escape(BS + 'cite{') + r'([^}]+)\}', body):
        for k in c.split(','):
            if k.strip() not in keys:
                print('MISSING CITE', f, k)
    for r in re.findall(re.escape(BS + 'ref{') + r'([^}]+)\}', body):
        if r not in labels:
            print('MISSING REF', f, r)
    b = body.replace(BS + '{', '').replace(BS + '}', '')
    if b.count('{') != b.count('}'):
        print('BRACE MISMATCH', f, b.count('{'), b.count('}'))
print('done')
