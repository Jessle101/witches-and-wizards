"""The rules in accounts/setup.sql. Usage: python3 rules.py "host=/tmp port=5544 user=postgres" """
import sys,uuid,json,psycopg2
from fake import Fake
F=Fake(sys.argv[1]);q=lambda t,*a,**k:F.sql(t,a,**k)[0][0];st=lambda n,e='z@z.zz':q('select public.ww_name_state(%s,%s)',n,e,role='anon')
def add(n,e,old=False,ok=True,t='t'*40):
    i=str(uuid.uuid4());F.sql("insert into auth.users(id,email,raw_user_meta_data,email_confirmed_at,created_at) values(%s,%s,%s,case when %s then now() end,now()-case when %s then interval '2 hours' else interval '0' end)",(i,e,json.dumps({'username':n,'ticket':t}),ok,old));return i
def no(f,*a,**k):
    try:f(*a,**k)
    except psycopg2.Error:return
    raise SystemExit(f'should fail: {a}')
for n in ['Merlin','abc','Max 2','魔法使い','ウィザード','마법사','巫 师','A'*15,'Modest','Admiral','1a2']:assert st(n)=='ok',n
for n in ['','   ','ab','巫师',' abc','abc ','a b c','a  b','12345','1 23','Admin','ad min','MOD 1','a_b','a.b','é','A'*16,'a-b','😀','ａ','a\tb','Привет','・',"x'--",'<b>']:assert st(n)=='bad',n
a=add('Merlin','a@a.aa');assert st('mERLIN')==st('Merlin')=='taken';no(add,'MERLIN','b@a.aa');no(add,'x_y','c@a.aa');no(add,None,'c@a.aa')
b=add('Old','o@a.aa',old=True,ok=False);assert st('Old')=='ok' and not F.user('o@a.aa')            # never verified for an hour: freed
b=add('New','n@a.aa',ok=False);assert st('new')=='taken' and st('new','n@a.aa')=='ok'
q0=lambda e,t:F.sql('select public.ww_abandon(%s,%s)',(e,t),'anon')
q0('n@a.aa','wrong'*8);assert F.user('n@a.aa');q0('n@a.aa','t'*40);assert not F.user('n@a.aa') and st('New')=='ok'
q0('a@a.aa','t'*40);assert F.user('a@a.aa')                                                      # a real account cannot be abandoned
sv=lambda i,d,r:q('select public.ww_save(%s,%s)',d,r,role='authenticated',uid=i);ld=lambda i,r=-1:q('select public.ww_load(%s)',r,role='authenticated',uid=i)
c=add('Max','m@a.aa');assert ld(a)=={'name':'Merlin','rev':0,'data':None};assert sv(a,'{"x":1}',0)==1 and sv(a,'{"x":2}',0)==-1 and sv(a,'{"x":2}',1)==2 and sv(a,'{"x":3}',1)==-1
assert ld(a)['data']=='{"x":2}' and ld(a,2)['data'] is None and ld(c)['data'] is None and sv(c,'{"y":1}',0)==1 and ld(a)['data']=='{"x":2}'
no(sv,a,'nonsense',2);no(sv,a,'[1]',2);no(sv,a,'{"a":"'+'x'*1000001+'"}',2);no(sv,None,'{}',0)
for r in 'anon','authenticated':
    for t in 'select * from public.saves','select * from public.players','delete from public.saves',"update public.players set name='x'",'select * from auth.users':no(F.sql,t,(),r,a)
no(F.sql,'select public.ww_save(%s,%s)',('{}',0),'anon');no(F.sql,'select public.ww_claim(%s)',('x',),'anon')
assert q('select public.ww_claim(%s)','max',role='authenticated',uid=a)=='taken' and q('select public.ww_claim(%s)','Merl 2',role='authenticated',uid=a)=='ok' and st('Merlin')=='ok'
F.sql("update auth.users set email_confirmed_at=now()-interval '1 day'");assert q('select public.ww_claim(%s)','Again',role='authenticated',uid=a)=='late'
F.sql('delete from auth.users where id=%s',(a,));assert not F.sql('select 1 from public.saves where id=%s',(a,));print('account rules OK')
