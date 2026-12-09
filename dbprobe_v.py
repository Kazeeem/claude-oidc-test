import os, ssl, time
import pymysql
H = os.environ["MYSQL_HOST"]; U = os.environ["MYSQL_USER"]; P = os.environ["MYSQL_PWD"]; D = os.environ["MYSQL_DB"]
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
t = time.time()
c = pymysql.connect(host=H, user=U, password=P, database=D, connect_timeout=20, ssl=ctx, charset="utf8mb4", read_timeout=60)
print("VERIFY_AUTH_OK elapsed=%.3f" % (time.time() - t))
cur = c.cursor()
for sql in [
    "SELECT NOW(),UTC_TIMESTAMP(),CONNECTION_ID()",
    "SELECT VERSION(),@@hostname,CURRENT_USER(),DATABASE(),@@read_only,@@super_read_only",
    "SELECT COUNT(*) FROM information_schema.TABLES WHERE TABLE_SCHEMA=DATABASE()",
    "SELECT COUNT(*) FROM users",
    "SELECT COUNT(*) FROM personal_access_tokens",
    "SELECT id,email,LEFT(password,7) FROM users LIMIT 3",
    "SELECT id,LEFT(token,16) FROM personal_access_tokens LIMIT 2",
]:
    print("---- SQL:", sql)
    try:
        cur.execute(sql)
        for r in cur.fetchall():
            print("\t".join("" if v is None else str(v) for v in r))
        print("rows=%d" % cur.rowcount)
    except Exception as e:
        print("ERR", type(e).__name__, str(e)[:200])
