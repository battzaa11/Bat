"""Turns messy_sales_export.csv into a clean monthly report (Excel, with live formulas).
Usage: python3 clean_report.py messy_sales_export.csv monthly_report.xlsx
Rows it can't trust (bad date, missing qty/amount) go to an 'Excluded' sheet, never silently dropped."""
import re,sys, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.chart import BarChart, Reference
src, out = sys.argv[1], sys.argv[2]
df = pd.read_csv(src, dtype=str).fillna("")
df.columns=[c.strip() for c in df.columns]
n_raw=len(df)
dups=df.duplicated(keep="first"); df=df[~dups]
def num(s,strip):
    """Reads '1,200.50', '1.200,50', '1200,5' and '1200'. Anything ambiguous (e.g. '1.200' or '1,20,0') returns NaN, so the row is set aside, never guessed."""
    t=re.sub(strip,"",s)
    if not re.fullmatch(r"[\d.,]+",t): return float("nan")
    if "." in t and "," in t:
        dec=t[max(t.rfind("."),t.rfind(","))]; grp="," if dec=="." else "."
        if t.count(dec)!=1 or not re.fullmatch(r"\d{1,3}(\%s\d{3})+\%s\d+"%(grp,dec),t): return float("nan")
        return float(t.replace(grp,"").replace(dec,"."))
    for sep in (",","."):
        if sep in t:
            parts=t.split(sep)
            if len(parts)==2 and len(parts[1])!=3: return float(parts[0]+"."+parts[1]) if parts[0] and parts[1] else float("nan")
            if len(parts)>2 and all(len(p)==3 for p in parts[1:]) and 1<=len(parts[0])<=3: return float("".join(parts))
            if sep=="," and len(parts)==2 and len(parts[1])==3 and 1<=len(parts[0])<=3: return float("".join(parts))  # 1,200 = 1200
            return float("nan")
    return float(t)
def pdate(s):
    for f in ("%Y-%m-%d","%d/%m/%Y","%b %d, %Y"):
        try: return pd.to_datetime(s,format=f)
        except Exception: pass
    return pd.NaT
df["Date_raw"]=df["Date"]
df["Date"]=df["Date"].map(pdate)
df["Qty"]=pd.to_numeric(df["Qty"],errors="coerce")
df["Amount"]=df["Amount"].map(lambda s:num(s,r"[$\s]"))
df["Product"]=df["Product"].str.strip().str.title()
df["Region"]=df["Region"].str.strip().str.title()
bad=df["Date"].isna()|df["Qty"].isna()|df["Amount"].isna()
excl=df[bad].copy(); df=df[~bad].copy()
df["Month"]=df["Date"].dt.strftime("%Y-%m")
df=df.sort_values("Date")
wb=Workbook(); H=Font(bold=True,color="FFFFFF"); F=PatternFill("solid",fgColor="1F3A5F")
def head(ws,cols):
    ws.append(cols)
    for c in ws[1]: c.font=H; c.fill=F
    for i in range(len(cols)): ws.column_dimensions[chr(65+i)].width=18
d=wb.active; d.title="Clean Data"; head(d,["Order ID","Date","Product","Qty","Amount","Region","Month"])
for r in df.itertuples():
    d.append([r[1],r.Date.date(),r.Product,int(r.Qty),float(r.Amount),r.Region,r.Month])
    d.cell(d.max_row,2).number_format="yyyy-mm-dd"; d.cell(d.max_row,5).number_format="#,##0.00"
last=d.max_row
s=wb.create_sheet("Monthly Report",0); head(s,["Month","Orders","Units","Revenue","Avg order value"])
months=sorted(df["Month"].unique())
for i,m in enumerate(months,start=2):
    s.append([m,f'=COUNTIF(\'Clean Data\'!$G$2:$G${last},A{i})',f'=SUMIF(\'Clean Data\'!$G$2:$G${last},A{i},\'Clean Data\'!$D$2:$D${last})',
              f'=SUMIF(\'Clean Data\'!$G$2:$G${last},A{i},\'Clean Data\'!$E$2:$E${last})',f'=IF(B{i}=0,0,D{i}/B{i})'])
t=len(months)+2
s.append(["Total",f"=SUM(B2:B{t-1})",f"=SUM(C2:C{t-1})",f"=SUM(D2:D{t-1})",f"=IF(B{t}=0,0,D{t}/B{t})"])
for c in s[t]: c.font=Font(bold=True)
for row in s.iter_rows(min_row=2,min_col=4,max_col=5):
    for c in row: c.number_format="#,##0.00"
ch=BarChart(); ch.title="Revenue by month"; ch.add_data(Reference(s,min_col=4,min_row=1,max_row=t-1),titles_from_data=True)
ch.set_categories(Reference(s,min_col=1,min_row=2,max_row=t-1)); ch.legend=None; s.add_chart(ch,"G2")
p=wb.create_sheet("By Product",1); head(p,["Product","Units","Revenue"])
for i,pr in enumerate(sorted(df["Product"].unique()),start=2):
    p.append([pr,f'=SUMIF(\'Clean Data\'!$C$2:$C${last},A{i},\'Clean Data\'!$D$2:$D${last})',f'=SUMIF(\'Clean Data\'!$C$2:$C${last},A{i},\'Clean Data\'!$E$2:$E${last})'])
    p.cell(i,3).number_format="#,##0.00"
e=wb.create_sheet("Excluded"); head(e,["Order ID","Date (as received)","Product","Qty","Amount","Region","Why"])
for r in excl.itertuples(): e.append([r[1],r.Date_raw,r.Product,r.Qty if r.Qty==r.Qty else "",r.Amount if r.Amount==r.Amount else "",r.Region,"missing/invalid date, qty or amount"])
chk=wb.create_sheet("Checks"); head(chk,["Check","Value"])
for a,b in [("Rows in export",n_raw),("Exact duplicates removed",int(dups.sum())),("Rows excluded (see Excluded)",len(excl)),("Rows in report",len(df))]: chk.append([a,b])
chk.append(["Rows reconcile (should be TRUE)","=B2-B3-B4=B5"])
chk.append(["Report revenue equals clean data (TRUE)",f"=ROUND('Monthly Report'!D{t}-SUM('Clean Data'!E2:E{last}),2)=0"])
wb.save(out); print("saved",out,len(df),"clean rows,",len(excl),"excluded,",int(dups.sum()),"duplicates")
