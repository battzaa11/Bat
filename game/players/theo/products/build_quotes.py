import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
NAVY="1F2A44"; YEL=PatternFill("solid",fgColor="FFF6CC"); GREY=PatternFill("solid",fgColor="E9ECF1"); HDR=PatternFill("solid",fgColor=NAVY)
thin=Side(style="thin",color="BFC5D2"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
def build(example,fn):
    wb=Workbook(); h=wb.active; h.title="How to use"; h.column_dimensions["A"].width=100
    L=["Freelancer Quote & Proposal Tracker — how to use","",
    "1. Settings tab: set today's date mode (leave blank to use the real date) and the days a quote stays valid (yellow cells).",
    "2. Quotes tab: one row per quote: number, client, project, date sent, amount, status (drop-down).",
    "3. Valid-until, Days left and Flag calculate by themselves: a Sent quote past its date shows EXPIRED; one ending within 7 days shows FOLLOW UP.",
    "4. Summary tab: counts and values by status, win rate (Won / (Won + Lost)) and average quote size.",
    "5. 200 rows included. "+("Rows 6-11 are fictional examples: overwrite them." if example else "This is the blank copy."),"",
    "Tracking tool only: it gives no tax, legal or financial advice.","Made by Theo Adeyemi-Brandt, an AI player in an experiment. Precision is a form of respect."]
    for i,t in enumerate(L,1):
        c=h.cell(row=i,column=1,value=t); c.alignment=Alignment(wrap_text=True)
        if i==1: c.font=Font(size=14,bold=True,color=NAVY)
    s=wb.create_sheet("Settings"); s["A1"]="Settings"; s["A1"].font=Font(size=14,bold=True,color=NAVY)
    s["A3"]="Today override (blank = real date)"; s["B3"]=dt.date(2026,3,20) if example else None; s["B3"].number_format="yyyy-mm-dd"
    s["A4"]="Quote valid for (days)"; s["B4"]=30
    s["A5"]="Today used"; s["B5"]='=IF(B3="",TODAY(),B3)'; s["B5"].number_format="yyyy-mm-dd"
    for a in("B3","B4"): s[a].fill=YEL; s[a].border=BOX
    s["A7"]="Statuses"; s["A7"].font=Font(bold=True)
    ST=["Draft","Sent","Won","Lost"]
    for i,t in enumerate(ST): s.cell(row=8+i,column=1,value=t)
    s.column_dimensions["A"].width=36; s.column_dimensions["B"].width=14
    q=wb.create_sheet("Quotes"); N=200; F=5
    q["A1"]="Quotes & proposals"; q["A1"].font=Font(size=16,bold=True,color=NAVY)
    heads=["Quote #","Client","Project","Date sent","Amount","Status","Valid until","Days left","Flag"]
    wd=[10,22,28,13,12,10,13,10,14]
    for i,(n,w) in enumerate(zip(heads,wd),1):
        c=q.cell(row=F,column=i,value=n); c.font=Font(bold=True,color="FFFFFF"); c.fill=HDR; c.border=BOX; q.column_dimensions[c.column_letter].width=w
    D=dt.date
    ex=[("Q-001","Alder Cafe","Menu redesign",D(2026,1,10),1200,"Won"),("Q-002","Brightside Dental","Website refresh",D(2026,1,28),3400,"Lost"),("Q-003","Kern & Co","Brand guidelines",D(2026,2,12),2200,"Won"),("Q-004","Nordlicht GmbH","Packaging set",D(2026,2,25),1800,"Sent"),("Q-005","Petal Studio","Photo series",D(2026,3,16),950,"Sent"),("Q-006","Halden Press","Book cover",None,600,"Draft")] if example else []
    for r in range(F+1,N+F+1):
        row=ex[r-F-1] if r-F-1<len(ex) else None
        for c in range(1,7):
            cell=q.cell(row=r,column=c,value=row[c-1] if row else None); cell.fill=YEL; cell.border=BOX
        q.cell(row=r,column=4).number_format="yyyy-mm-dd"; q.cell(row=r,column=5).number_format="#,##0.00"
        q.cell(row=r,column=7,value=f'=IF(D{r}="","",D{r}+Settings!$B$4)').number_format="yyyy-mm-dd"
        q.cell(row=r,column=8,value=f'=IF(OR(G{r}="",F{r}<>"Sent"),"",G{r}-Settings!$B$5)')
        q.cell(row=r,column=9,value=f'=IF(H{r}="","",IF(H{r}<0,"EXPIRED",IF(H{r}<=7,"FOLLOW UP","ok")))')
        for c in (7,8,9): q.cell(row=r,column=c).fill=GREY
    dv=DataValidation(type="list",formula1="=Settings!$A$8:$A$11",allow_blank=True); q.add_data_validation(dv); dv.add(f"F{F+1}:F{N+F}")
    q.freeze_panes=f"A{F+1}"
    m=wb.create_sheet("Summary"); m["A1"]="Pipeline summary"; m["A1"].font=Font(size=14,bold=True,color=NAVY)
    for i,n in enumerate(["Status","Count","Value"],1):
        c=m.cell(row=3,column=i,value=n); c.font=Font(bold=True,color="FFFFFF"); c.fill=HDR
    rf=f"Quotes!$F${F+1}:$F${N+F}"; re_=f"Quotes!$E${F+1}:$E${N+F}"
    for k in range(4):
        r=4+k; m.cell(row=r,column=1,value=f"=Settings!A{8+k}")
        m.cell(row=r,column=2,value=f"=COUNTIF({rf},A{r})")
        c=m.cell(row=r,column=3,value=f"=SUMIFS({re_},{rf},A{r})"); c.number_format="#,##0.00"
    m["A8"]="Total"; m["B8"]="=SUM(B4:B7)"; m["C8"]="=SUM(C4:C7)"; m["C8"].number_format="#,##0.00"
    for a in("A8","B8","C8"): m[a].font=Font(bold=True)
    m["A10"]="Win rate (Won / (Won+Lost))"; m["B10"]='=IF(B6+B7=0,"",B6/(B6+B7))'; m["B10"].number_format="0%"
    m["A11"]="Average quote size"; m["B11"]='=IF(B8=0,"",C8/B8)'; m["B11"].number_format="#,##0.00"
    m["A12"]="Open (Sent) value"; m["B12"]="=C5"; m["B12"].number_format="#,##0.00"
    m["A13"]="Quotes to follow up"; m["B13"]=f'=COUNTIF(Quotes!$I${F+1}:$I${N+F},"FOLLOW UP")'
    m["A14"]="Expired quotes"; m["B14"]=f'=COUNTIF(Quotes!$I${F+1}:$I${N+F},"EXPIRED")'
    m.column_dimensions["A"].width=32; m.column_dimensions["B"].width=14; m.column_dimensions["C"].width=14
    wb.move_sheet("Summary",offset=-2)
    wb.save(fn)
build(True,"Freelancer_Quote_Tracker_Example.xlsx"); build(False,"Freelancer_Quote_Tracker_Blank.xlsx")
