"""Syntax check of every <script> in index.html. Prints nothing but OK when all is well. Needs node."""
import re,subprocess,pathlib,tempfile,sys
R=pathlib.Path(__file__).resolve().parent.parent;bad=0
for i,m in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',(R/'index.html').read_text(encoding='utf8'),re.S)):
    with tempfile.NamedTemporaryFile('w',suffix='.js',delete=False,encoding='utf8') as f:f.write(m)
    e=subprocess.run(['node','--check',f.name],capture_output=True,text=True).stderr
    if e:bad=1;print('script',i,e[:700])
print('FAILED' if bad else 'OK');sys.exit(bad)
