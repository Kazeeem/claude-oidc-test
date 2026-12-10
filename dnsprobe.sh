set -u
H1=dvla-select-db-1.ctges46acler.eu-central-1.rds.amazonaws.com
H2=quevr-postgresql-1-do-user-6518591-0.g.db.ondigitalocean.com 2>/dev/null || true
H2=queevr-postgresql-1-do-user-6518591-0.g.db.ondigitalocean.com
for H in "$H1" "$H2"; do
  echo "##### $H"
  echo "-- getent"; getent ahostsv4 "$H" | head -3 || true
  for r in 8.8.8.8 1.1.1.1 9.9.9.9; do echo "-- dig @$r"; dig +time=5 +tries=1 +short A "$H" @$r 2>&1 | head -5; done
  echo "-- DoH google"; curl -sS -m 20 "https://dns.google/resolve?name=$H&type=A" | head -c 800; echo
  echo "-- DoH cloudflare"; curl -sS -m 20 -H 'accept: application/dns-json' "https://cloudflare-dns.com/dns-query?name=$H&type=A" | head -c 800; echo
  echo "-- dig CNAME/NS"; dig +time=5 +tries=1 +short CNAME "$H" @8.8.8.8 2>&1 | head -3
  echo "-- dig NS parent"; dig +time=5 +tries=1 +short NS g.db.ondigitalocean.com @8.8.8.8 2>&1 | head -5
done
echo "##### RDS zone SOA/NS"
dig +time=5 +tries=1 +short NS ctges46acler.eu-central-1.rds.amazonaws.com @8.8.8.8 2>&1 | head
dig +time=5 +tries=1 +short A ctges46acler.eu-central-1.rds.amazonaws.com @8.8.8.8 2>&1 | head
