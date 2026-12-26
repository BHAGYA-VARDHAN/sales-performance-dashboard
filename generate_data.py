"""Creates SIMULATED sales data (fixed seed, so reruns give identical files)."""
import csv, random, datetime as dt
random.seed(42)
products={"Laptop":("Electronics",45000),"Smartphone":("Electronics",18000),"Headphones":("Accessories",2000),
          "Keyboard":("Accessories",1200),"Office Chair":("Furniture",6500),"Desk":("Furniture",9000)}
regions=["West","North","South","East"]
start=dt.date(2025,1,1)
days=[start+dt.timedelta(i) for i in range(365)]
leads=[];orders=[]
for d in days:
    for r,w in zip(regions,[1.3,1.1,1.0,0.7]):
        n=max(1,int(random.gauss(12,3)*w*(1.4 if d.month in(10,11) else 1)))
        k=sum(random.random()<(0.14 if r=="East" else 0.22) for _ in range(n))
        leads.append([d.isoformat(),r,n])
        for _ in range(k):
            p=random.choices(list(products),[10,20,30,20,12,8])[0]
            cat,price=products[p]
            q=random.choices([1,2,3],[80,15,5])[0]
            disc=random.choice([0,0,0,5,10])
            orders.append([f"O{len(orders)+1:05d}",d.isoformat(),r,p,cat,q,price,disc])
# deliberately dirty rows, to demonstrate validation
bad=[orders[10][:],orders[20][:],orders[30][:],orders[40][:]]
bad[1][0]="X00001";bad[1][5]=-2
bad[2][0]="X00002";bad[2][2]=""
bad[3][0]="X00003";bad[3][6]=0
def save(f,h,rows):
    with open(f,"w",newline="") as o:
        w=csv.writer(o);w.writerow(h);w.writerows(rows)
save("data/orders_raw.csv",["order_id","order_date","region","product","category","quantity","unit_price","discount_pct"],orders+bad)
save("data/leads.csv",["lead_date","region","leads"],leads)
