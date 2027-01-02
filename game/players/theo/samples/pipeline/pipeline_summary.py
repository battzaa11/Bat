"""Sorts messy_pipeline.csv into a clean pipeline summary with live formulas.
Usage: python3 pipeline_summary.py messy_pipeline.csv pipeline_summary.xlsx
BASE currency (below) is the one currency this workbook adds up. A row in another currency is NOT converted (no exchange rate is invented): it goes to 'Excluded' with the reason. A "$" or "£" symbol that disagrees with the row's Currency column is kept, but flagged in 'Sorted' and counted on 'Checks' for a person to look at.
Stage names are normalised by the editable STAGES map. Unknown stages go to 'Needs a look'; unreadable rows to 'Excluded'. Nothing is silently dropped."""
import sys,re,pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
STAGES={"lead":"Lead","contacted":"Contacted","quoted":"Quoted","won":"Won","lost":"Lost","on hold":"On hold"}  # editable
BASE="GBP"  # editable
SYM={"$":"USD","£":"GBP","€":"EUR"}
ORDER=["Lead","Contacted","Quoted","Won","Lost","On hold","Needs a look"]
src,out=sys.argv[1],sys.argv[2]
df=pd.read_csv(src,dtype=str).fillna(""); n_raw=len(df)
dups=df.duplicated(keep="first"); df=df[~dups].copy()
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
    for f in ("%Y-%m-%d","%d/%m/%Y"):
        try: return pd.to_datetime(s,format=f)
        except Exception: pass
    return pd.NaT
def pval(s):
    return abs(num(s,r"[$£€\-\s]"))   # sign is ignored: a deal value is a size, not a gain or loss
df["D"]=df["Date"].map(pdate); df["V"]=df["Value"].map(pval)
df["Cur"]=df["Currency"].str.strip().str.upper()
def sym_clash(r):
    m=re.search(r"[$£€]",r.Value); return bool(m) and r.Cur!="" and SYM[m.group()]!=r.Cur
df["Clash"]=df.apply(sym_clash,axis=1)
def why(r):
    if pd.isna(r.D): return "date unreadable"
    if pd.isna(r.V): return "value unreadable"
    if r.Cur!=BASE: return "currency %s is not %s (not converted)"%(r.Cur or "blank",BASE)
    return ""
df["Why"]=df.apply(why,axis=1); bad=df["Why"]!=""; excl=df[bad]; df=df[~bad].copy()
df["Stage2"]=df["Stage"].map(lambda s:STAGES.get(s.strip().lower(),"Needs a look")); df=df.sort_values("D")
wb=Workbook(); H=Font(bold=True,color="FFFFFF"); F=PatternFill("solid",fgColor="1F3A5F")
def head(ws,cols):
    ws.append(cols)
    for c in ws[1]: c.font=H; c.fill=F
    for i in range(len(cols)): ws.column_dimensions[chr(65+i)].width=24
d=wb.active; d.title="Sorted"; head(d,["Date","Client","Stage","Value","Currency symbol check"])
for r in df.itertuples(): d.append([r.D.to_pydatetime(),(r.Client.strip().title() if r.Client.isupper() else r.Client.strip()) or "(no client name)",r.Stage2,r.V,"symbol disagrees with Currency column - look" if r.Clash else ""])
n=len(df)+1
for r in range(2,n+1): d.cell(r,1).number_format="yyyy-mm-dd"
s=wb.create_sheet("Summary",0); head(s,["Stage","Deals","Total value","Share of deals"])
for i,st in enumerate(ORDER,start=2):
    s.append([st,f'=COUNTIF(Sorted!$C$2:$C${n},A{i})',f'=SUMIF(Sorted!$C$2:$C${n},A{i},Sorted!$D$2:$D${n})',f'=IF($B${len(ORDER)+2}=0,0,B{i}/$B${len(ORDER)+2})'])
t=len(ORDER)+2; s.append(["Total",f"=SUM(B2:B{t-1})",f"=SUM(C2:C{t-1})",f"=SUM(D2:D{t-1})"])
for r in range(2,t+1): s.cell(r,3).number_format="#,##0.00"; s.cell(r,4).number_format="0.0%"
s.append([]); s.append(["Open pipeline value (Lead + Contacted + Quoted)","", "=C2+C3+C4"]); s.cell(t+2,3).number_format="#,##0.00"
s.append(["Won deals as a share of Won + Lost (a record, not a forecast)","","=IF(B5+B6=0,0,B5/(B5+B6))"]); s.cell(t+3,3).number_format="0.0%"
e=wb.create_sheet("Excluded"); head(e,["Date (as received)","Client","Stage","Value (as received)","Currency","Why excluded"])
for r in excl.itertuples(): e.append([r.Date,r.Client,r.Stage,r.Value,r.Currency,r.Why])
c=wb.create_sheet("Checks"); head(c,["Check","Value"])
c.append(["Rows in export",n_raw]); c.append(["Duplicates removed",int(dups.sum())]); c.append(["Rows excluded",len(excl)])
c.append(["Rows sorted","=COUNT(Sorted!D2:D%d)"%n]); c.append(["Rows reconcile (TRUE)","=B2-B3-B4=B5"])
c.append(["Summary total equals Sorted (TRUE)",f"=ROUND(Summary!C{t},2)=ROUND(SUM(Sorted!D2:D{n}),2)"])
c.append(["Deals in 'Needs a look' (review these)","=Summary!B8"])
c.append(["Sorted rows whose symbol disagrees with Currency (review these)",'=COUNTIF(Sorted!E2:E%d,"symbol*")'%n])
wb.save(out); print("saved",len(df),"sorted",len(excl),"excluded",int(dups.sum()),"dups")
