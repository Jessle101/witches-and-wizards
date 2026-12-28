"""A stand-in for Supabase: the sign-in service in memory, on top of a real Postgres that runs accounts/setup.sql. Emails land in `mails`."""
import json,random,threading,time,uuid,http.server,pathlib,psycopg2
R=pathlib.Path(__file__).resolve().parent.parent.parent
class Fake:
    def __init__(s,dsn):
        s.dsn=dsn;s.mails=[];s.tok={};s.ref={};s.codes={};s.down=False;s.gap=60;s.log=[];s.lock=threading.RLock()
        c=psycopg2.connect(dsn);c.autocommit=True;s.c=c;q=c.cursor()
        q.execute("""drop schema if exists public cascade;create schema public;drop schema if exists auth cascade;create schema auth;
        do $$begin create role anon;exception when duplicate_object then null;end$$;do $$begin create role authenticated;exception when duplicate_object then null;end$$;
        grant usage on schema public,auth to anon,authenticated;
        create table auth.users(id uuid primary key,email text unique,pw text,raw_user_meta_data jsonb,email_confirmed_at timestamptz,confirmation_sent_at timestamptz,created_at timestamptz default now());
        create function auth.uid() returns uuid language sql stable as $$select nullif(current_setting('request.uid',true),'')::uuid$$;grant execute on function auth.uid() to anon,authenticated;""")
        for _ in 1,2:q.execute((R/'accounts/setup.sql').read_text())
        H=type('H',(http.server.BaseHTTPRequestHandler,),{'log_message':lambda *a:None,'do_OPTIONS':lambda h:s.out(h,200,{}),'do_POST':lambda h:s.go(h),'do_PUT':lambda h:s.go(h)})
        s.srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=s.srv.serve_forever,daemon=True).start();s.url=f'http://127.0.0.1:{s.srv.server_port}'
    def sql(s,t,a=(),role=None,uid=None):
        with s.lock:
            q=s.c.cursor();q.execute("select set_config('request.uid',%s,false)",(uid or '',))
            if role:q.execute('set role '+role)
            try:q.execute(t,a);return q.fetchall() if q.description else None
            finally:q.execute('reset role')
    def out(s,h,n,d):
        b=json.dumps(d).encode();h.send_response(n)
        for k,v in{'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*, authorization','Access-Control-Allow-Methods':'*','Content-Type':'application/json','Content-Length':str(len(b))}.items():h.send_header(k,v)
        h.end_headers();h.wfile.write(b)
    def user(s,e):
        r=s.sql('select id::text,pw,raw_user_meta_data,email_confirmed_at from auth.users where email=%s',(e,));return r and r[0]
    def sess(s,id,e,m):
        a,r=uuid.uuid4().hex,uuid.uuid4().hex;s.tok[a]=id;s.ref[r]=(id,e,m);return{'access_token':a,'refresh_token':r,'expires_in':3600,'user':{'id':id,'email':e,'user_metadata':m}}
    def mail(s,e,k):
        if time.time()-s.codes.get(e,(0,0,0))[2]<s.gap:return False
        c=f'{random.randrange(10**6):06}';s.codes[e]=(c,k,time.time());s.mails.append((e,k,c));return True
    def go(s,h):
        b=json.loads(h.rfile.read(int(h.headers.get('Content-Length') or 0)) or '{}');p=h.path;s.log.append(p)
        if s.down:h.close_connection=True;h.connection.close();return
        try:n,d=s.do(p,b,s.tok.get((h.headers.get('Authorization') or '')[7:]))
        except psycopg2.Error as x:n,d=(500,{'code':500,'error_code':'unexpected_failure'}) if 'auth/v1' in p else (400,{'code':x.pgcode,'message':str(x)})
        s.out(h,n,d)
    def do(s,p,b,uid):
        E=lambda n,c:(n,{'error_code':c})
        if '/rpc/' in p:
            f=p.split('/')[-1];k=list(b);return 200,s.sql(f"select public.{f}({','.join(x+'=>%s' for x in k)})",[b[x] for x in k],'authenticated' if uid else 'anon',uid)[0][0]
        e=b.get('email')
        if p.endswith('/signup'):
            u=s.user(e)
            if u and u[3]:return 200,{'id':str(uuid.uuid4()),'identities':[]}
            if u and time.time()-s.codes.get(e,(0,0,0))[2]<s.gap:return E(429,'over_email_send_rate_limit')
            if not u:s.sql('insert into auth.users(id,email,pw,raw_user_meta_data,confirmation_sent_at) values(%s,%s,%s,%s,now())',(str(uuid.uuid4()),e,b['password'],json.dumps(b['data'])))
            s.mail(e,'signup');return 200,{'id':'x','identities':[{}]}
        if p.endswith('/verify'):
            c=s.codes.get(e)
            if not c or c[0]!=b['token'] or (b['type']=='recovery')!=(c[1]=='recovery'):return E(403,'otp_expired')
            s.codes[e]=('',c[1],c[2]);s.sql('update auth.users set email_confirmed_at=coalesce(email_confirmed_at,now()) where email=%s',(e,));u=s.user(e);return 200,s.sess(u[0],e,u[2])
        if p.endswith('/resend') or p.endswith('/recover'):
            if s.user(e) and not s.mail(e,'signup' if p.endswith('/resend') else 'recovery'):return E(429,'over_email_send_rate_limit')
            return 200,{}
        if 'grant_type=password' in p:
            u=s.user(e)
            if not u or u[1]!=b['password']:return E(400,'invalid_credentials')
            return (200,s.sess(u[0],e,u[2])) if u[3] else E(400,'email_not_confirmed')
        if 'grant_type=refresh' in p:
            r=s.ref.pop(b['refresh_token'],None);return (200,s.sess(*r)) if r else E(400,'refresh_token_not_found')
        if p.endswith('/user'):
            if not uid:return E(403,'bad_jwt')
            if s.sql('select pw from auth.users where id=%s',(uid,))[0][0]==b['password']:return E(422,'same_password')
            s.sql('update auth.users set pw=%s where id=%s',(b['password'],uid));return 200,{}
        if '/logout' in p:
            for r in [r for r,v in s.ref.items() if v[0]==uid]:del s.ref[r]
            return 204,{}
        return 404,{}
