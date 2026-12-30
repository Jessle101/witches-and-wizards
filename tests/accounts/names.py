"""The name colour rules in the website's .github/server/names.sql. Usage: python3 names.py "host=/tmp port=5544 user=postgres" /path/to/mystix-site"""
import sys,uuid,json,pathlib
from fake import Fake
import psycopg2
F=Fake(sys.argv[1]);D=pathlib.Path(sys.argv[2])/'.github/server';fl=(D/'flairs.sql').read_text()
run=lambda t:F.sql(t.replace('%','%%'));run(fl[fl.index('create or replace function public.mx_ach('):fl.index('-- the 15 achievements')])
for _ in 1,2:run((D/'names.sql').read_text())
def add(n):
    i=str(uuid.uuid4());F.sql("insert into auth.users(id,email,raw_user_meta_data,email_confirmed_at) values(%s,%s,%s,now())",(i,n+'@x.xx',json.dumps({'username':n})));return i
q=lambda t,*a,**k:F.sql(t,a,**k)[0][0];my=lambda i:q('select public.mx_my_ink()',role='authenticated',uid=i);put=lambda i,k:q('select public.mx_set_ink(%s)',k,role='authenticated',uid=i);ink=lambda n:q('select public.mx_inks(%s)',[n],role='anon').get(n.lower())
rev={}
def sv(i,**d):rev[i]=q('select public.ww_save(%s,%s)',json.dumps(d),rev.get(i,0),role='authenticated',uid=i);assert rev[i]>0
got={ink(n) for n in 'aaa bbb ccc ddd eee fff ggg hhh iii jjj kkk lll'.split() if add(n)};assert got=={'black','white'},got
a=add('Merlin');first=ink('Merlin');assert first in('black','white') and my(a)=={'ink':first,'n':0,'have':['plain','black','white','red','darkblue','yellow']}
sv(a,look={'name':'white' if first=='black' else 'black'},ui={'inkNew':1});assert ink('Merlin')==first,'a default the player never chose'
sv(a,look={'name':'plain'},ui={});assert ink('Merlin')=='plain','older players keep Parchment'
assert put(a,'teal')=='locked' and put(a,'nope')=='locked' and put(a,None)=='locked' and put(a,'red')=='ok' and ink('MERLIN')=='red' and my(a)['n']==1
sv(a,look={'name':'plain'},ui={'inkSeen':1},bought=['name.teal','name.gold','back.eye',5]);assert ink('Merlin')=='plain' and my(a)['have'][6:]==['teal','gold']
assert put(a,'teal')=='ok' and ink('Merlin')=='teal' and my(a)['n']==2
sv(a,look={'name':'gold'},ui={'inkSeen':2,'ach':{'centurion':5}},bought=['name.gold']);assert ink('Merlin')=='gold' and 'steel' in my(a)['have']
sv(a,look={'name':'rainbow'},ui={},bought='x');assert ink('Merlin')==first,'not owned: the default'
assert ink('nobody')is None and q('select public.mx_inks(null)',role='anon')=={}
for t in 'select public.mx_my_ink()',"select public.mx_set_ink('red')",'select * from public.inks',"select public.mx_ink('%s')"%a:
    try:F.sql(t,(),'anon')
    except psycopg2.Error:continue
    raise SystemExit('open to everyone: '+t)
print('name colour rules OK')
