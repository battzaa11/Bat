"""Sorts messy_expenses.csv into categories by keyword rules (editable below) and builds a workbook with live formulas.
Usage: python3 sort_expenses.py messy_expenses.csv expense_summary.xlsx
Unmatched rows go to 'Needs a look'; unreadable rows go to 'Excluded'. Nothing is silently dropped."""
import sys, re, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
REFUND_WORDS=["refund","refunded","credit note","reversal"]  # editable: a description containing one of these is money back, so it is subtracted
# Whole words only; "non-refundable", "refundable" and "refundable fare" are NOT refunds (a fare you cannot get back is a cost).
REFUND_RE=re.compile(r"(?<![\w-])(?:"+"|".join(re.escape(w) for w in REFUND_WORDS)+r")s?(?![\w])")
# A refund word that is negated ("no refund", "no-refund fare", "not refunded") means the money is NOT coming back: a cost.
NEGATED_RE=re.compile(r"\b(?:no|not|non|without)[\s-]+(?:credit note|reversal|refund\w*)")
RULES={"Software":["adobe","zoom","domain"],"Travel":["train","airline"],"Workspace":["cowork"],"Printing & supplies":["paperco","print shop"],"Meals with clients":["cafe"]}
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
def pamt(s):
    s=s.strip(); neg=s.startswith("(") or s.startswith("-")
    return abs(num(s,r"[()\-\s]"))
df["D"]=df["Date"].map(pdate); df["A"]=df["Amount"].map(pamt)
bad=df["D"].isna()|df["A"].isna(); excl=df[bad]; df=df[~bad].copy()
def cat(t):
    t=t.lower()
    t=REFUND_RE.sub("",NEGATED_RE.sub("",t))
    for c,ks in RULES.items():
        if any(k in t for k in ks): return c
    return "Needs a look"
df["Refund"]=df["Description"].str.lower().map(lambda t:bool(REFUND_RE.search(NEGATED_RE.sub("",t))))
df["A"]=df["A"].where(~df["Refund"],-df["A"])
df["Cat"]=df["Description"].map(cat); df["Month"]=df["D"].dt.strftime("%Y-%m"); df=df.sort_values("D")
wb=Workbook(); H=Font(bold=True,color="FFFFFF"); F=PatternFill("solid",fgColor="1F3A5F")
def head(ws,cols):
    ws.append(cols)
    for c in ws[1]: c.font=H; c.fill=F
    for i in range(len(cols)): ws.column_dimensions[chr(65+i)].width=22
d=wb.active; d.title="Sorted"; head(d,["Date","Description","Amount (refunds negative)","Category","Month"])
for r in df.itertuples():
    d.append([r.D.date(),r.Description.title(),float(r.A),r.Cat,r.Month]); d.cell(d.max_row,1).number_format="yyyy-mm-dd"
last=d.max_row
cats=list(RULES)+["Needs a look"]; months=sorted(df["Month"].unique())
s=wb.create_sheet("Summary",0); head(s,["Category"]+months+["Total"])
for i,c in enumerate(cats,start=2):
    row=[c]
    for j,m in enumerate(months):
        col=chr(66+j); row.append(f"=SUMIFS(Sorted!$C$2:$C${last},Sorted!$D$2:$D${last},$A{i},Sorted!$E$2:$E${last},{col}$1)")
    row.append(f"=SUM(B{i}:{chr(65+len(months))}{i})"); s.append(row)
t=len(cats)+2; s.append(["Total"]+[f"=SUM({chr(66+j)}2:{chr(66+j)}{t-1})" for j in range(len(months)+1)])
for r in s.iter_rows(min_row=2):
    for c in r[1:]: c.number_format="#,##0.00"
    
for c in s[t]: c.font=Font(bold=True)
e=wb.create_sheet("Excluded"); head(e,["Date (as received)","Description","Amount (as received)","Why"])
for r in excl.itertuples(): e.append([r.Date,r.Description,r.Amount,"unreadable date or amount"])
k=wb.create_sheet("Checks"); head(k,["Check","Value"])
for a,b in [("Rows in export",n_raw),("Duplicates removed",int(dups.sum())),("Rows excluded",len(excl)),("Rows sorted",len(df)),("Refunds subtracted",int(df["Refund"].sum()))]: k.append([a,b])
k.append(["Rows reconcile (TRUE)","=B2-B3-B4=B5"])
k.append(["Summary total equals Sorted (TRUE)",f"=ROUND(Summary!{chr(65+len(months)+1)}{t}-SUM(Sorted!C2:C{last}),2)=0"])
wb.save(out); print("saved",len(df),"sorted",len(excl),"excluded",int(dups.sum()),"dups")
