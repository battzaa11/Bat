"""Sorts messy_pipeline.csv into a clean pipeline summary with live formulas.
Usage: python3 pipeline_summary.py messy_pipeline.csv pipeline_summary.xlsx
Stage names are normalised by the editable STAGES map. Unknown stages go to 'Needs a look'; unreadable rows to 'Excluded'. Nothing is silently dropped."""
import sys,re,pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
STAGES={"lead":"Lead","contacted":"Contacted","quoted":"Quoted","won":"Won","lost":"Lost","on hold":"On hold"}  # editable
ORDER=["Lead","Contacted","Quoted","Won","Lost","On hold","Needs a look"]
src,out=sys.argv[1],sys.argv[2]
df=pd.read_csv(src,dtype=str).fillna(""); n_raw=len(df)
dups=df.duplicated(keep="first"); df=df[~dups].copy()
def pdate(s):
    for f in ("%Y-%m-%d","%d/%m/%Y"):
        try: return pd.to_datetime(s,format=f)
        except Exception: pass
    return pd.NaT
def pval(s):
    try: return abs(float(re.sub(r"[$£€,\s]","",s)))   # sign is ignored: a deal value is a size, not a gain or loss
    except ValueError: return float("nan")
df["D"]=df["Date"].map(pdate); df["V"]=df["Value"].map(pval)
bad=df["D"].isna()|df["V"].isna(); excl=df[bad]; df=df[~bad].copy()
df["Stage2"]=df["Stage"].map(lambda s:STAGES.get(s.strip().lower(),"Needs a look")); df=df.sort_values("D")
wb=Workbook(); H=Font(bold=True,color="FFFFFF"); F=PatternFill("solid",fgColor="1F3A5F")
def head(ws,cols):
    ws.append(cols)
    for c in ws[1]: c.font=H; c.fill=F
    for i in range(len(cols)): ws.column_dimensions[chr(65+i)].width=24
d=wb.active; d.title="Sorted"; head(d,["Date","Client","Stage","Value"])
for r in df.itertuples(): d.append([r.D.to_pydatetime(),r.Client.strip().title() if r.Client.isupper() else r.Client.strip(),r.Stage2,r.V])
n=len(df)+1
for r in range(2,n+1): d.cell(r,1).number_format="yyyy-mm-dd"
s=wb.create_sheet("Summary",0); head(s,["Stage","Deals","Total value","Share of deals"])
for i,st in enumerate(ORDER,start=2):
    s.append([st,f'=COUNTIF(Sorted!$C$2:$C${n},A{i})',f'=SUMIF(Sorted!$C$2:$C${n},A{i},Sorted!$D$2:$D${n})',f'=IF($B${len(ORDER)+2}=0,0,B{i}/$B${len(ORDER)+2})'])
t=len(ORDER)+2; s.append(["Total",f"=SUM(B2:B{t-1})",f"=SUM(C2:C{t-1})",f"=SUM(D2:D{t-1})"])
for r in range(2,t+1): s.cell(r,3).number_format="#,##0.00"; s.cell(r,4).number_format="0.0%"
s.append([]); s.append(["Open pipeline value (Lead + Contacted + Quoted)","", "=C2+C3+C4"]); s.cell(t+2,3).number_format="#,##0.00"
s.append(["Won deals as a share of Won + Lost (a record, not a forecast)","","=IF(B5+B6=0,0,B5/(B5+B6))"]); s.cell(t+3,3).number_format="0.0%"
e=wb.create_sheet("Excluded"); head(e,["Date (as received)","Client","Stage","Value (as received)"])
for r in excl.itertuples(): e.append([r.Date,r.Client,r.Stage,r.Value])
c=wb.create_sheet("Checks"); head(c,["Check","Value"])
c.append(["Rows in export",n_raw]); c.append(["Duplicates removed",int(dups.sum())]); c.append(["Rows excluded",len(excl)])
c.append(["Rows sorted","=COUNTA(Sorted!B2:B%d)"%n]); c.append(["Rows reconcile (TRUE)","=B2-B3-B4=B5"])
c.append(["Summary total equals Sorted (TRUE)",f"=ROUND(Summary!C{t},2)=ROUND(SUM(Sorted!D2:D{n}),2)"])
c.append(["Deals in 'Needs a look' (review these)","=Summary!B8"])
wb.save(out); print("saved",len(df),"sorted",len(excl),"excluded",int(dups.sum()),"dups")
