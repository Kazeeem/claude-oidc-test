import os, ssl, time
import pymysql
H = os.environ["MYSQL_HOST"]; U = os.environ["MYSQL_USER"]; P = os.environ["MYSQL_PWD"]; D = os.environ["MYSQL_DB"]
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
c = pymysql.connect(host=H, user=U, password=P, database=D, connect_timeout=20, ssl=ctx, charset="utf8mb4", read_timeout=60)
print("W_AUTH_OK")
cur = c.cursor()
for sql in [
    "SHOW GRANTS FOR CURRENT_USER()",
    "SELECT @@session.transaction_read_only,@@global.read_only,@@global.super_read_only,@@global.offline_mode",
    "SELECT CURRENT_USER(),NOW(),DATABASE()",
]:
    print("---- SQL:", sql)
    try:
        cur.execute(sql)
        for r in cur.fetchall(): print("\t".join("" if v is None else str(v) for v in r))
    except Exception as e:
        print("ERR", type(e).__name__, str(e)[:200])
print("---- WRITE TEST: CREATE TEMPORARY TABLE")
try:
    cur.execute("CREATE TEMPORARY TABLE _vprobe (i INT)")
    cur.execute("INSERT INTO _vprobe VALUES (1)")
    cur.execute("SELECT COUNT(*) FROM _vprobe")
    print("TMP_WRITE_OK", cur.fetchone())
except Exception as e:
    print("TMP_WRITE_ERR", type(e).__name__, str(e)[:200])
