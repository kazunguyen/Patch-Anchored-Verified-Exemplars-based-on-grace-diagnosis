import re,sys
html=open(sys.argv[1],encoding='utf-8').read()
tex=open(sys.argv[2],encoding='utf-8').read().replace('\r','')
data=html.split('<script type="text/plain" id="data">')[1].split('</script>')[0]
blocks=re.split(r'^@@ ',data,flags=re.M)[1:]
for b in blocks:
    L=b.split('\n');h=L[0].split('|')
    if '--' not in L: continue
    i=L.index('--');j=L.index('++')
    old='\n'.join(L[i+1:j]).strip()
    n=tex.count(old)
    line=tex[:tex.find(old)].count('\n')+1 if n else -1
    flag='' if n==1 and line==int(h[1]) else '  <-- CHECK'
    print(h[0],'count',n,'line',line,'claimed',h[1],flag)
