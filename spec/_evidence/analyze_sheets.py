import sys, re, openpyxl, datetime as dt
from collections import Counter
p=sys.argv[1]
wb=openpyxl.load_workbook(p); wv=openpyxl.load_workbook(p,data_only=True)
def rel(f,r): return re.sub(r'([A-Z]+)%d\b'%r, r'\1{r}', f) if isinstance(f,str) else f
prev=None
for ws in wb.worksheets:
    v=wv[ws.title]; t=ws.title
    print("=====",repr(t))
    print(" K1",ws['K1'].value," L1",ws['L1'].value," M1",repr(ws['M1'].value))
    for a in ['B9','B10','F9','G9','P9','S9','F10','P10','S10']:
        print(f"  {a}: {ws[a].value!r} cached={v[a].value!r}")
    # data rows
    rows=[r for r in range(15,49) if ws.cell(r,22).value not in (None,'')]
    bf=[r for r in range(15,49) if ws.cell(r,2).value not in (None,'')]
    print("  raw V rows:",rows[:1],'..',rows[-1:],"n=",len(rows)," B formula rows:",bf[:1],'..',bf[-1:],"n=",len(bf))
    types=Counter((type(ws.cell(r,22).value).__name__) for r in rows)
    print("  V types:",dict(types))
    dts=[]
    for r in rows:
        x=ws.cell(r,22).value
        if isinstance(x,dt.datetime): d=x; 
        else:
            try: d=dt.datetime.strptime(x.strip(),"%d.%m.%Y %H:%M:%S")
            except Exception as e: d=None; print("   unparsed",r,repr(x))
        dts.append((r,d,x))
    if dts: print("  first",dts[0][2]," last",dts[-1][2])
    odd=[(r,x) for r,d,x in dts if isinstance(x,dt.datetime)]
    if odd: print("  datetime cells:",[(r,str(x)) for r,x in odd])
    # gaps/dups
    ds=[d.date() for r,d,x in dts if d]
    gaps=[(ds[i],ds[i+1]) for i in range(len(ds)-1) if (ds[i+1]-ds[i]).days!=1]
    if gaps: print("  date gaps/dups:",gaps)
    st=Counter(str(ws.cell(r,23).value) for r in rows); st2=Counter(str(ws.cell(r,30).value) for r in rows)
    print("  W status:",dict(st)," AD status:",dict(st2))
    X=[ws.cell(r,24).value for r in rows]; print("  X(Нараб) not24:",[(r,ws.cell(r,24).value) for r in rows if ws.cell(r,24).value!=24])
    sumZ=sum((ws.cell(r,26).value or 0) for r in rows); sumAA=sum((ws.cell(r,27).value or 0) for r in rows)
    sumY=sum((ws.cell(r,25).value or 0) for r in rows); sumX=sum((ws.cell(r,24).value or 0) for r in rows)
    print(f"  sumZ(V1)={sumZ:.3f} sumAA={sumAA:.3f} sumY(Q)={sumY:.3f} sumX={sumX}")
    if prev:
        pt,pF,pG,pP,pS,pz,pa,py,px=prev
        def c(a,b): return "OK" if abs(a-b)<1e-6 else f"DIFF {a-b:.4f}"
        print(f"  CONT vs {pt}: F9 {c(ws['F9'].value or 0,pF+pz)} G9 {c(ws['G9'].value or 0,pG+pa)} P9 {c(ws['P9'].value or 0,pP+py)} S9 {c(ws['S9'].value or 0,pS+px)}")
    prev=(t,ws['F9'].value or 0,ws['G9'].value or 0,ws['P9'].value or 0,ws['S9'].value or 0,sumZ,sumAA,sumY,sumX)
    # formula pattern check rows 15..48
    pats={}
    for col in range(2,22):
        cnt=Counter()
        for r in range(15,49):
            f=ws.cell(r,col).value; cnt[repr(rel(f,r))]+=1
        pats[openpyxl.utils.get_column_letter(col)]=dict(cnt)
    print("  col patterns:",{k:v for k,v in pats.items()})
    print("  row49:",{c.coordinate:c.value for c in ws[49] if c.value is not None})
    print("  row49 cached:",{c.coordinate:c.value for c in v[49] if c.value is not None})
    al=[(c.coordinate,c.value) for row in ws.iter_rows(min_col=38,max_col=47) for c in row if c.value is not None]
    print("  AL:AU n=",len(al),al[:6])
    other=[(c.coordinate,c.value) for row in ws.iter_rows(min_col=33,max_col=37) for c in row if c.value is not None]
    print("  AG:AK:",other[:10])
    extra=[(c.coordinate,repr(c.value)[:60]) for row in ws.iter_rows(min_row=47,max_row=62) for c in row if c.value is not None and c.row!=49]
    print("  rows47-62:",extra)
