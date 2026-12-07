import sys, openpyxl, csv
wb=openpyxl.load_workbook(sys.argv[1]); ws=wb['10.26 2']
for r in range(27,33): print(r,[ws.cell(r,c).value for c in range(22,33)])
raw=open(sys.argv[2],'rb').read(); print("BOM",raw[:3]==b'\xef\xbb\xbf',"CRLF",raw.count(b'\r\n'),"LF",raw.count(b'\n'),"ends CRLF",raw.endswith(b'\r\n'))
rows=list(csv.reader(raw.decode('utf-8-sig').splitlines()))
print("title",rows[0]); print("hdr",rows[1]); print("n data",len(rows)-2)
for r in rows[2:6]: print(r)
from collections import Counter
print("status",Counter(r[1] for r in rows[2:]),Counter(r[8] for r in rows[2:]))
print("hdr equal to sheet V13:AF13:",rows[1]==[ws.cell(13,c).value for c in range(22,33)])
