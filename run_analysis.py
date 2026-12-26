import sqlite3,csv,re
db=sqlite3.connect(":memory:")
db.execute("create table orders_raw(order_id text,order_date text,region text,product text,category text,quantity int,unit_price real,discount_pct real)")
db.execute("create table leads(lead_date text,region text,leads int)")
for f,t in [("data/orders_raw.csv","orders_raw"),("data/leads.csv","leads")]:
    r=list(csv.reader(open(f)))[1:]
    db.executemany(f"insert into {t} values({','.join('?'*len(r[0]))})",r)
for s in open("sql/analysis.sql").read().split(";"):
    if s.strip():
        c=db.execute(s)
        if c.description:
            print([d[0] for d in c.description]);[print(x) for x in c.fetchall()];print()
q=lambda s:db.execute(s).fetchone()[0]
raw=q("select count(*) from orders_raw");clean=q("select count(*) from orders_clean")
checks={"raw rows":raw,"clean rows":clean,"rows removed":raw-clean,
"duplicate ids left":q("select count(*)-count(distinct order_id) from orders_clean"),
"invalid rows left":q("select count(*) from orders_clean where quantity<=0 or unit_price<=0 or region=''")}
open("evidence/validation_results.txt","w").write("".join(f"{k}: {v}\n" for k,v in checks.items()));print(checks)
# export clean file for the BI tool
c=db.execute("select * from orders_clean order by order_id")
with open("data/orders_clean.csv","w",newline="") as o:
    w=csv.writer(o);w.writerow([d[0] for d in c.description]);w.writerows(c)
