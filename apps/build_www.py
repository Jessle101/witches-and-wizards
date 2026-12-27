"""Makes apps/www/: the files that go inside every app (start page, game, fonts)."""
import json,pathlib,re,shutil
A=pathlib.Path(__file__).resolve().parent;R=A.parent;W=A/'www'
v=json.loads((A/'version.json').read_text())
shutil.rmtree(W,ignore_errors=True);(W/'fonts').mkdir(parents=True)
css=''
for name,weight,slug in [('Alegreya Sans',w,'alegreya-sans') for w in (500,700,800,900)]+[('Grenze Gotisch',700,'grenze-gotisch'),('Jacquard 24',400,'jacquard-24')]:
    f=f'{slug}-latin-{weight}-normal.woff2';shutil.copy(R/'fonts'/f,W/'fonts'/f)
    css+=f"@font-face{{font-family:'{name}';font-weight:{weight};font-display:block;src:url(fonts/{f}) format('woff2')}}\n"
(W/'fonts.css').write_text(css)
game=(R/'index.html').read_text(encoding='utf8')
assert '__t=' not in game,'this is a test build'
assert len(re.findall(r'<link href="https://fonts\.googleapis\.com[^>]*>',game))==1
(W/'game.html').write_text(game,encoding='utf8')
s=(A/'www-src'/'index.html').read_text(encoding='utf8')
for k in ('game','app'):
    assert s.count(f'%{k}%')==1;s=s.replace(f'%{k}%',str(v[k]))
(W/'index.html').write_text(s,encoding='utf8');print('apps/www/ written, game',v['game'],'app',v['app'])
