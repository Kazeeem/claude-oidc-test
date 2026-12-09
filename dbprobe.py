import os,sys,ssl,time,hashlib
import pymysql
H=os.environ["MYSQL_HOST"];U=os.environ["MYSQL_USER"];P=os.environ["MYSQL_PWD"];D=os.environ["MYSQL_DB"]
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
t=time.time()
c=pymysql.connect(host=H,user=U,password=P,database=D,connect_timeout=20,ssl=ctx,charset="utf8mb4",read_timeout=60)
print("AUTH_OK elapsed=%.3f"%(time.time()-t))
cur=c.cursor()
def q(sql,tag=None):
    print("---- SQL: "+sql)
    try:
        cur.execute(sql)
        rows=cur.fetchall()
        for r in rows: print("\t".join("" if v is None else str(v) for v in r)[:4000])
        print("rows=%d"%len(rows))
    except Exception as e:
        print("ERR",type(e).__name__,str(e)[:300])
for s in ["SELECT VERSION(),@@hostname,CURRENT_USER(),DATABASE(),@@read_only,@@super_read_only","SHOW DATABASES"]:
    q(s)
q("SELECT @@lower_case_table_names,@@version_comment,@@time_zone,@@sql_mode")
q("SELECT TABLE_NAME,TABLE_ROWS,ROUND(DATA_LENGTH/1024) FROM information_schema.TABLES WHERE TABLE_SCHEMA=DATABASE() ORDER BY TABLE_ROWS DESC")
