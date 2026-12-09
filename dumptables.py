import os,sys,ssl
import pymysql
H=os.environ["MYSQL_HOST"];U=os.environ["MYSQL_USER"];P=os.environ["MYSQL_PWD"];D=os.environ["MYSQL_DB"]
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
c=pymysql.connect(host=H,user=U,password=P,database=D,connect_timeout=20,ssl=ctx,charset="utf8mb4",read_timeout=120)
cur=c.cursor()
TABLES=["users","personal_access_tokens","password_reset_tokens","memorial_memberships","condolence_settings","contribution_settings","guest_check_in_settings","activity_logs","media","media_attachments","memorials","contribution_instructions","contribution_records","guests","live_journeys"]
cur.execute("SELECT @@session.transaction_read_only")
for t in TABLES:
    print("="*20,t,"="*20)
    try:
        cur.execute("SELECT COLUMN_NAME,COLUMN_TYPE FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=%s ORDER BY ORDINAL_POSITION",(t,))
        cols=[r[0] for r in cur.fetchall()]
        print("COLS:",",".join(cols))
        if not cols: continue
        cur.execute("SELECT * FROM `%s` LIMIT 300"%t)
        for r in cur.fetchall():
            print(" | ".join(("" if v is None else str(v)) for v in r)[:2500])
    except Exception as e:
        print("ERR",type(e).__name__,str(e)[:300])
