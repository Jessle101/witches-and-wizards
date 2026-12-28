"""Writes site/: exactly what goes in the root of the GitHub Pages repo. app.json tells the apps about this version."""
import hashlib,json,pathlib,re,shutil
R=pathlib.Path(__file__).resolve().parent.parent;S=R/'site';S.mkdir(exist_ok=True)
s=(R/'index.html').read_text(encoding='utf8');A='<meta name="apple-mobile-web-app-capable" content="yes">'
assert s.count(A)==1 and '__t=' not in s
v=json.loads((R/'apps/version.json').read_text());log=int(re.search(r'# Change log: v(\d+)',(R/'CHANGELOG.md').read_text(encoding='utf8')).group(1))
assert v['game']==log,f"apps/version.json says v{v['game']}, CHANGELOG.md says v{log}";assert v['required']<=v['game']
L='<link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-512.png">'
b=s.replace(L,'').replace(A,A+L).encode()
(S/'index.html').write_bytes(b);(S/'app.json').write_text(json.dumps({'version':v['game'],'required':v['required'],'app':v['app'],'sha256':hashlib.sha256(b).hexdigest()})+'\n')
for f in ('README.md','icon-180.png','icon-512.png'):shutil.copy(R/f,S/f)
(S/'.nojekyll').write_text('');print('site/ written, game',v['game'],'required',v['required'])
