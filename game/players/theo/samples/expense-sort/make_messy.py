"""Makes an invented messy expense export for a fictional freelancer ('Sample Studio'). Not real data."""
import random,csv
random.seed(7)
items=[("PAPERCO STATIONERY",18.5),("Adobe Subscription",24.99),("CITY TRAIN TICKET",6.2),("coworking day pass",15),("Zoom Pro",13.99),("Cafe Lumen client meeting",9.4),("domain renewal",12),("Print shop flyers",41),("Airline fare",120),("Gym membership",30)]
rows=[]
for i in range(60):
    n,a=random.choice(items); m=random.randint(7,11); d=random.randint(1,28)
    f=random.choice(["%04d-%02d-%02d","%02d/%02d/%04d"])
    ds=f%(2026,m,d) if f.startswith("%04d") else f%(d,m,2026)
    amt=round(a*random.uniform(.9,1.1),2)
    rows.append([ds,n.upper() if i%3==0 else n,random.choice([f"-{amt}",f"({amt})",f"{amt}"]) ,"GBP"])
rows.append(rows[3][:]); rows.append(["bad","Mystery vendor","?","GBP"])
random.shuffle(rows)
rows+=[["2026-09-12","Refund - Zoom Pro overcharge","13.99","GBP"],["03/10/2026","AIRLINE FARE REFUND","(60.00)","GBP"],["2026-09-20","Train ticket (non-refundable)","42.00","GBP"],["2026-10-02","Zoom Pro refunded","13.99","GBP"],["2026-10-05","Airline no refund fare","95.00","GBP"]]  # refunds, appended last so earlier rows stay the same
csv.writer(open("messy_expenses.csv","w",newline="")).writerows([["Date","Description","Amount","Currency"]]+rows)
