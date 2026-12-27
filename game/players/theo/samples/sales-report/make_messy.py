# Generates the invented, deliberately messy export (fictional shop "Brightside Candles", sample data only).
import random, csv
random.seed(7)
prods={"Cedar Candle":18,"Lavender Candle":16,"Citrus Candle":15,"Gift Set":42,"Wick Trimmer":9}
regions=["north","North ","SOUTH","south","East","west"," West"]
fmts=["%Y-%m-%d","%d/%m/%Y","%b %d, %Y"]
import datetime as d
rows=[]
for i in range(120):
    day=d.date(2026,7,1)+d.timedelta(days=random.randint(0,182))
    p=random.choice(list(prods)); q=random.randint(1,6)
    price=prods[p]; amt=f"${q*price:,.2f}" if random.random()<.8 else f"{q*price}"
    rows.append([f"ORD-{1000+i}",day.strftime(random.choice(fmts)),p if random.random()<.85 else p.lower(),q,amt,random.choice(regions)])
rows.append(rows[5]); rows.append(rows[40])           # duplicates
rows.append(["ORD-9999","2026-08-02","Cedar Candle","","",  "north"])  # blank row-ish
rows.append(["ORD-9998","not a date","Gift Set",1,"$42.00","south"])
random.shuffle(rows)
with open("messy_sales_export.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["Order ID","Date","Product","Qty","Amount","Region"]); w.writerows(rows)
