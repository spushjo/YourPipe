import sys, openpyxl
wb=openpyxl.load_workbook(sys.argv[1])
print(wb.sheetnames)
for n in ['06.21','до 01.07','с 01. 07','01.23','10.26 2']:
    if n not in wb.sheetnames: continue
    ws=wb[n]
    hdr=None
    for r in range(1,30):
        for c in range(1,40):
            v=ws.cell(r,c).value
            if isinstance(v,str) and v.strip()=='Сутки': hdr=(r,c)
    tot=None
    for r in range(1,80):
        for c in range(1,10):
            if ws.cell(r,c).value=='ИТОГО:': tot=(r,c)
    raw=[ws.cell(hdr[0],c).value for c in range(20,40)] if hdr else None
    print(n,ws.dimensions,"merged",len(ws.merged_cells.ranges),"Сутки at",hdr,"ИТОГО at",tot,"F9",ws['F9'].value,"row13 V..",raw)
    if tot: print("   tot formulas:",{c.coordinate:c.value for c in ws[tot[0]] if isinstance(c.value,str) and c.value.startswith('=')})
