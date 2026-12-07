import sys, openpyxl, csv, datetime as dt, io
p=sys.argv[1]; wb=openpyxl.load_workbook(p)
ws=wb['10.25']
print("B3:",ws['B3'].value); print("R52:",ws['R52'].value)
print("AL:AU 10.25:")
for row in ws.iter_rows(min_row=1,max_row=62,min_col=38,max_col=47):
    vals=[c.value for c in row]
    if any(v is not None for v in vals): print(" ",row[0].row,[str(v)[:19] if v is not None else '' for v in vals])
# template identity across sheets
base=wb['10.25']
def sig(ws):
    s={}
    for row in ws.iter_rows(min_row=1,max_row=62,max_col=21):
        for c in row:
            if isinstance(c.value,str) and not c.value.startswith('=') and c.row not in range(15,47): s[c.coordinate]=c.value
    return s, sorted(map(str,ws.merged_cells.ranges))
bs,bm=sig(base)
for w in wb.worksheets[1:]:
    s,m=sig(w)
    d={k:(bs.get(k),s.get(k)) for k in set(bs)|set(s) if bs.get(k)!=s.get(k)}
    print(w.title,"merged same:",m==bm,"label diffs:",d)
# AL:AU identical across sheets?
def al(ws): return [(c.coordinate,c.value) for row in ws.iter_rows(min_col=38,max_col=47) for c in row if c.value is not None]
print("AL:AU identical in all sheets:",all(al(w)==al(base) for w in wb.worksheets))
# formats
for a in ['B9','B10','B15','V15','F9','P9','S9','E15','K15','N15','T15','T49','N49','M49']:
    c=base[a]; print(a,"fmt",repr(c.number_format),"font",c.font.name,c.font.sz,"bold",c.font.b)
print("col widths:",{k:round(v.width,1) for k,v in base.column_dimensions.items() if v.width})
print("hidden cols:",[k for k,v in base.column_dimensions.items() if v.hidden])
print("print area",base.print_area,"orient",base.page_setup.orientation,"paper",base.page_setup.paperSize,"fitToWidth",base.page_setup.fitToWidth,"scale",base.page_setup.scale,"print_title",base.print_title_rows)
print("defined names:",list(wb.defined_names.keys()) if hasattr(wb.defined_names,'keys') else wb.defined_names)
print("cond fmt:",len(base.conditional_formatting._cf_rules) if hasattr(base.conditional_formatting,'_cf_rules') else base.conditional_formatting)
print("data validations:",len(base.data_validations.dataValidation))
print("images:",len(base._images),"freeze",base.freeze_panes,"sheet state",[ (w.title,w.sheet_state) for w in wb.worksheets if w.sheet_state!='visible'])
print("row heights sample:",{k:v.height for k,v in list(base.row_dimensions.items())[:20] if v.height})
