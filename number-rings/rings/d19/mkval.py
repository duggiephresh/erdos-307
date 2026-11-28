import sys,subprocess
t,n,cap,tot=map(int,sys.argv[1:5]); known=[tuple(map(int,x.split(','))) for x in sys.argv[5:]]
out=subprocess.run([sys.executable,'gen.py',str(t),str(n),str(cap)],capture_output=True,text=True).stdout.split('\n')
h=out[0].split(); els=[tuple(map(int,l.split())) for l in out[1:] if l]
def canon(a,b): return max((a,b),(-a,-b))
kk=[canon(*k) for k in known]
keep=[]
for e in els:
    if e[:2] in kk: keep.append(e)
assert len(keep)==len(kk),(keep,kk)
for e in els:
    if e not in keep and len(keep)<tot: keep.append(e)
print(h[0],h[1],len(keep))
for e in keep: print(*e)
