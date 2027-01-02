"""The rules in accounts/history.sql. Needs a local Postgres: python3 history.py "host=/tmp port=5544 user=postgres" """
import sys,uuid,json,psycopg2
from fake import Fake,R
F=Fake(sys.argv[1]);F.sql("create or replace function public.mx_seated() returns boolean language sql as $$select true$$")
H=(R/'accounts/history.sql').read_text()
for _ in 1,2:F.sql(H)
i=str(uuid.uuid4());F.sql("insert into auth.users(id,email,raw_user_meta_data,email_confirmed_at) values(%s,'m@x.zz',%s,now())",(i,json.dumps({'username':'Max'})))
D=lambda ach,pts,earned,bought=():json.dumps({'run':None,'points':pts,'bought':list(bought),'ui':{'ach':{f'a{k}':1 for k in range(ach)}},'stats':{'n':{'points':earned}}})
sv=lambda d,r:F.sql('select public.ww_save(%s,%s)',(d,r),'authenticated',i)[0][0];past=lambda:F.sql("select rev,why,achievements,points from public.ww_past('max')")
n=sv(D(36,8,20),0);assert n==1 and past()==[]
n=sv(D(44,149,161),n);assert [x[:2] for x in past()]==[(1,'hour')]
for k in range(5):n=sv(D(44,150+k,162+k),n)
assert len(past())==1,past()                                             # not more than one an hour
n=sv(D(36,8,20),n);p=past();assert p[0][1]=='less' and p[0][2]==44 and p[0][3]=='154',p     # the bad day: the good save is kept
r=F.sql("select public.ww_restore('Max',%s)",(p[0][0],))[0][0];assert r==n+1;n=r
g=F.sql('select public.ww_load(-1)',(),'authenticated',i)[0][0];assert g['rev']==n and json.loads(g['data'])['points']==154 and sv(D(44,1,166),n-1)==-1
n=sv(D(44,1,166,['name.gold']),n);assert n>0;n=sv(D(44,6,166),n);assert past()[0][1]=='less'   # a purchase went missing
for k in range(60):F.sql("update public.saves_past set kept=kept-interval '5 hours'");n=sv(D(44,k,200+k),n)
c=F.sql('select count(*) from public.saves_past')[0][0];assert 20<=c<=70,c
F.sql("alter table public.saves_past rename to gone");n=sv(D(45,1,999),n);assert n>0;F.sql("alter table public.gone rename to saves_past")   # a save goes through even when the history is broken
n=sv('{"points":"x","ui":[1]}',n);assert n>0
for who in 'anon','authenticated':
    for t in "select * from public.saves_past","select public.ww_past('Max')","select public.ww_restore('Max',1)","delete from public.saves_past":
        try:F.sql(t,(),who,i)
        except psycopg2.Error:continue
        raise SystemExit('should fail: '+t)
F.sql('delete from auth.users where id=%s',(i,));assert F.sql('select count(*) from public.saves_past')[0][0]==0;print('history OK',c,'copies kept')
