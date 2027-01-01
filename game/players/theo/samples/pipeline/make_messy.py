"""Makes an invented messy client-pipeline export for a fictional freelancer ('Sample Studio'). Not real data."""
import csv,random
random.seed(11)
clients=["Fern & Co (fictional)","Harbor Bakery (fictional)","Lumen Dental (fictional)","Pike Cycles (fictional)","Olive Row Cafe (fictional)","Tidewater Legal (fictional)"]
stages=["lead","Lead","contacted","QUOTED","quoted","won","Won","lost","LOST","on hold"]
rows=[]
for i in range(30):
    c=random.choice(clients); s=random.choice(stages); v=random.choice([450,800,1200,2500,3000,650])
    d=random.randint(1,28); m=random.choice([10,11,12])
    ds=("%04d-%02d-%02d"%(2026,m,d)) if i%2 else ("%02d/%02d/%04d"%(d,m,2026))
    rows.append([ds,c,s,random.choice([f"{v}",f"{v:,}.00",f"${v}",f"-{v}"]),"GBP"])
rows.append(rows[2][:]); rows.append(["soon","Mystery client","quoted","?","GBP"]); rows.append(["2026-12-05","Lumen Dental (fictional)","quoted","1500","USD"]); rows.append(["2026-12-09","","lead","700","GBP"]); rows.append(["2026-12-01","Pike Cycles (fictional)","negotiating","900","GBP"])
random.shuffle(rows)
csv.writer(open("messy_pipeline.csv","w",newline="")).writerows([["Date","Client","Stage","Value","Currency"]]+rows)
