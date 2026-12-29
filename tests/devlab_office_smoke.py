"""Run from the installed DevLab directory with python3 -B - < this_file."""
import devlab as d
import fcntl
from pathlib import Path
lock = open('lock', 'a')
fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
original_root = d.ROOT
import tempfile

with tempfile.TemporaryDirectory(dir=d.ROOT) as tmp:
 d.ROOT=Path(tmp)
 d.SAVE=d.ROOT/'work.tar'
 for cmd in ["""set -e
python3 -I - <<'PY'
import openpyxl,docx,defusedxml
w=openpyxl.Workbook()
w.active.append(['金额',12,30])
w.save('test.xlsx')
a=docx.Document()
a.add_paragraph('合计42')
a.save('test.docx')
from pathlib import Path
Path('calc.py').write_text('def total(xs): return sum(xs)\\nassert total([])==0 and total([-2,2])==0 and total([12,30])==42')
Path('test.pdf').write_bytes(b'%PDF-1.4\\n1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\\n2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\\n3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 300 300] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >> endobj\\n4 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\\n5 0 obj << /Length 38 >> stream\\nBT /F1 12 Tf 20 100 Td (LAB42) Tj ET\\nendstream endobj\\ntrailer << /Root 1 0 R /Size 6 >>\\n%%EOF')
PY
echo 'int main(){return 6*7!=42;}' > check.cpp""",
"""set -e
python3 -I calc.py
python3 -I -c "import docx,openpyxl; assert docx.Document('test.docx').paragraphs[0].text=='合计42'; assert list(openpyxl.load_workbook('test.xlsx',read_only=True).active.values)==[('金额',12,30)]"
pdftotext -layout test.pdf - | grep LAB42
g++ -std=c++17 -Wall -Wextra check.cpp -o check
./check
echo PASS"""]:
  r=d.shell(cmd)
  print(r['exit_code'],r['saved'],r['output'][-500:])
  assert r['saved']
d.ROOT = original_root
import weixin_files as b
import tempfile
b.lab.CURRENT=d.CURRENT
with tempfile.TemporaryDirectory(dir=d.ROOT) as tmp:
 b.lab.ROOT=Path(tmp)
 b.lab.SAVE=Path(tmp)/'work.tar'
 b.CACHE=Path(tmp)/'cache'
 docs=b.CACHE/'documents'
 docs.mkdir(parents=True)
 f=docs/'doc_abcdef123456_示例.csv'
 f.write_text('name,amount\nA,12\nB,30\n')
 a=b.inbound(str(f))
 import shlex
 r=b.lab.shell("""python3 -I - """+shlex.quote(a['path'])+""" <<'PY'
import csv,sys,openpyxl,docx
v=sum(int(x['amount']) for x in csv.DictReader(open(sys.argv[1])))
assert v==42
w=openpyxl.Workbook()
w.active.append(['合计',v])
w.save('output.xlsx')
a=docx.Document()
a.add_paragraph('合计'+str(v))
a.save('output.docx')
PY""")
 assert r['saved'],r['output'][-200:]
 for ext in ['xlsx','docx']:
  result=b.outbound('output.'+ext)
  path=Path(result['reply_line'][6:])
  assert path.is_relative_to(b.CACHE) and path.read_bytes()[:2]==b'PK' and path.stat().st_mode&511==384
  print(ext,'OK')
