"""build_sv.py INDIR OUTDIR : Swamini Vato, one file per ~60 talks: 'GU:' / 'EN:' lines, transliteration dropped, '[p/n]' closes a talk."""
import re,sys,os,glob
i,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True); G=re.compile('[\u0a80-\u0aff]'); D=re.compile('[āīūṛṣṇṭḍśñṃḥṅḷ]'); GD=str.maketrans("૦૧૨૩૪૫૬૭૮૯","0123456789")
tot=0
for f in sorted(glob.glob(i+"/sv_?.txt")):
    p=re.search(r"sv_(\d)",f)[1]; out=[]; n=0
    for l in open(f):
        l=l.strip()
        if not l or l=="/" or l.startswith("## ") or re.match(r"^(પ્રકરણ|વાત):",l): continue
        m=re.match(r"^\(?([૦-૯]+)/([૦-૯]+)\)?$",l)
        if m: out.append(f"[{m[1].translate(GD)}/{m[2].translate(GD)}] <- number of the talk above"); n+=1; continue
        if re.match(r"^\(?\d+/\d+\)?$",l): continue
        if G.search(l): out.append("GU: "+l)
        elif len(D.findall(l))/len(l)>0.035: continue
        elif len(l)>2 and not re.match(r"^[A-Z][\w ,’'-]{2,60}\(\d+\.\d+\)$",l): out.append("EN: "+l)
    k=0; blk=[]; c=0
    for x in out:
        blk.append(x)
        if x.startswith("["): c+=1
        if c==60: k+=1; open(f"{o}/sv_{p}_{k:02d}.txt","w").write("\n".join(blk)+"\n"); tot+=sum(map(len,blk)); blk=[]; c=0
    if blk: k+=1; open(f"{o}/sv_{p}_{k:02d}.txt","w").write("\n".join(blk)+"\n"); tot+=sum(map(len,blk))
    print(p,"talks",n,"files",k)
print("chars",tot)
