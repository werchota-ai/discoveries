"""Independent solver. Input: transcript.tsv in the same folder (or a path as second argument). Language model: wordfreq (modern English word list).
Finds one-to-one alphabets by hill climbing on 4-letter patterns inside words. Locked-ad test, leave-one-out, controls."""
import csv,json,re,sys,numpy as np
from pathlib import Path
from wordfreq import top_n_list,word_frequency
H=Path(__file__).resolve().parent; SRC=Path(sys.argv[2]) if len(sys.argv)>2 else H/"transcript.tsv"; OUT=Path(sys.argv[3]) if len(sys.argv)>3 else H/"solution_rerun.json"; rng=np.random.default_rng(18950821); AZ="abcdefghijklmnopqrstuvwxyz"
T=np.full((27,)*4,0.0)
for w in top_n_list("en",60000):
    if re.fullmatch("[a-z]+",w):
        f=word_frequency(w,"en"); s=[26,26]+[ord(c)-97 for c in w]+[26]
        for i in range(len(s)-3): T[tuple(s[i:i+4])]+=f
T=np.log10(T/T.sum()+1e-9)
WORDS=set(w for w in top_n_list("en",20000) if len(w)>1 or w in("a","i"))
ads={r["date"]:re.findall("[a-z]+",r["ciphertext"].lower()) for r in csv.DictReader(open(SRC),delimiter="\t")}
LATE="1895-09-03"; late=ads.pop(LATE,None)  # found after the first key was fixed: only read with the key, never used to find it
def grams(ws):
    o=[]
    for w in ws:
        s=[26,26]+[ord(c)-97 for c in w]+[26]; o+=[s[i:i+4] for i in range(len(s)-3)]
    return np.array(o)
def score(k,g): return T[k[g[:,0]],k[g[:,1]],k[g[:,2]],k[g[:,3]]].sum()
def solve(ws,n):
    g=grams(ws); res=[]
    for _ in range(n):
        k=np.append(rng.permutation(26),26); b=score(k,g); up=True
        while up:
            up=False
            for i in range(26):
                for j in range(i+1,26):
                    k[i],k[j]=k[j],k[i]; s=score(k,g)
                    if s>b+1e-9: b=s; up=True
                    else: k[i],k[j]=k[j],k[i]
        res.append((b,k.copy()))
    res.sort(key=lambda x:-x[0]); return res
dec=lambda k,ws:[ "".join(AZ[k[ord(c)-97]] for c in w) for w in ws]
hits=lambda ws:sum(len(w) for w in ws if w in WORDS)
N=int(sys.argv[1]) if len(sys.argv)>1 else 60; out={}
allw=[w for a in ads.values() for w in a]
r=solve(allw,N); k=r[0][1]; seen=sorted(set("".join(allw)))
out["all"]={"score":r[0][0],"restarts":N,"restarts_reaching_best":sum(abs(x[0]-r[0][0])<1e-6 for x in r),"next_distinct":next((x[0] for x in r if x[0]<r[0][0]-1e-6),None),
 "key":{c:AZ[k[ord(c)-97]] for c in seen},"count":{c:"".join(allw).count(c) for c in seen},"not_seen":[c for c in AZ if c not in seen],"plain":{d:" ".join(dec(k,a)) for d,a in ads.items()}}
print(json.dumps(out["all"],indent=1,default=float))
L="1895-08-21"; out["locked"]={}
for d in ads:
    kk=solve([w for x,a in ads.items() if x!=d for w in a],N if d==L else 20)[0][1]
    p=dec(kk,ads[d]); out["locked"][d]={"plain":" ".join(p),"word_letters":hits(p),"letters":sum(map(len,p))}
    print("held out",d,out["locked"][d])
g=grams(ads[L]); real=out["locked"][L]["word_letters"]
ktrain=None
M=200000; hs=np.empty(M,int); sc=np.empty(M)
for i in range(M):
    q=np.append(rng.permutation(26),26); hs[i]=hits(dec(q,ads[L])); sc[i]=score(q,g)
kl=solve([w for x,a in ads.items() if x!=L for w in a],N)[0][1]
out["random_keys"]={"n":M,"max_word_letters":int(hs.max()),"reaching_real":int((hs>=real).sum()),"real_word_letters":real,"real_score":float(score(kl,g)),"best_random_score":float(sc.max())}
# harder control: solver trained on letter-scrambled ads, then applied to the locked ad
tr=[w for x,a in ads.items() if x!=L for w in a]; res=[]
for _ in range(200):
    s=list("".join(tr)); rng.shuffle(s); s="".join(s); w=[];i=0
    for t in tr: w.append(s[i:i+len(t)]); i+=len(t)
    q=solve(w,3)[0][1]; res.append((hits(dec(q,ads[L])),float(score(q,g))))
out["scrambled_training"]={"n":200,"max_word_letters":max(x[0] for x in res),"best_score":max(x[1] for x in res)}
if late:
    p=dec(k,late); out["late_ad"]={"date":LATE,"plain":" ".join(p),"word_letters":hits(p),"letters":sum(map(len,p))}; print(out["late_ad"])
print(out["random_keys"],out["scrambled_training"]); json.dump(out,open(OUT,"w"),indent=1,default=float)
