import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
NAVY="1F2A44"; YEL=PatternFill("solid",fgColor="FFF6CC"); GREY=PatternFill("solid",fgColor="E9ECF1"); HDR=PatternFill("solid",fgColor=NAVY)
thin=Side(style="thin",color="BFC5D2"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
N=100
wb=Workbook(); ws=wb.active; ws.title="Invoice Tracker"
ws["A1"]="Free Invoice Tracker"; ws["A1"].font=Font(size=16,bold=True,color=NAVY)
ws["A2"]="Yellow cells are yours. Grey cells calculate. Default payment terms (days):"; ws["A2"].font=Font(italic=True,color=NAVY)
ws["H2"]=14; ws["H2"].fill=YEL; ws["H2"].border=BOX
ws["A3"]="Example rows 8-10 are fictional: overwrite them with your own. Tracking tool only; no tax, legal or financial advice."; ws["A3"].font=Font(size=9,color="666666")
# summary
labs=[("Total invoiced",f"=SUM(E8:E{N+7})","#,##0.00"),("Received",f'=SUMIFS(E8:E{N+7},I8:I{N+7},"Paid")',"#,##0.00"),("Outstanding",f'=SUMIFS(E8:E{N+7},I8:I{N+7},"Open")+SUMIFS(E8:E{N+7},I8:I{N+7},"Overdue")',"#,##0.00"),("Overdue invoices",f'=COUNTIF(I8:I{N+7},"Overdue")',"0")]
for i,(l,f,nf) in enumerate(labs):
    ws.cell(row=4,column=1+i*2,value=l).font=Font(bold=True,color=NAVY)
    c=ws.cell(row=5,column=1+i*2,value=f); c.number_format=nf; c.fill=GREY; c.border=BOX; c.font=Font(bold=True,size=12)
names=["Invoice #","Client","Description","Issue date","Amount","Terms (days)","Due date","Date paid","Status"]
for i,(n,w) in enumerate(zip(names,[12,22,28,13,13,11,13,13,12]),1):
    c=ws.cell(row=7,column=i,value=n); c.font=Font(bold=True,color="FFFFFF"); c.fill=HDR; c.alignment=Alignment(horizontal="center",wrap_text=True); c.border=BOX
    ws.column_dimensions[c.column_letter].width=w
ws.freeze_panes="A8"
# NOTE header row is 7; summary refs start at row 8
ex=[("INV-1001","Alder & Finch","Brand refresh",dt.date(2026,10,5),1200,dt.date(2026,10,17)),
    ("INV-1002","Northgate Dental","Website build",dt.date(2026,11,2),2400,None),
    ("INV-1003","Quill Books","Copy edit",dt.date(2026,12,15),450,None)]
for r in range(8,N+8):
    row=ex[r-8] if r-8<len(ex) else None
    vals=[row[0],row[1],row[2],row[3],row[4],None,None,row[5]] if row else [None]*8
    for c,v in enumerate(vals,1):
        cell=ws.cell(row=r,column=c,value=v); cell.fill=YEL; cell.border=BOX
    ws.cell(row=r,column=4).number_format="yyyy-mm-dd"; ws.cell(row=r,column=8).number_format="yyyy-mm-dd"; ws.cell(row=r,column=5).number_format="#,##0.00"
    ws.cell(row=r,column=6,value=f'=IF(D{r}="","",$H$2)')
    ws.cell(row=r,column=7,value=f'=IF(D{r}="","",D{r}+F{r})').number_format="yyyy-mm-dd"
    ws.cell(row=r,column=9,value=f'=IF(D{r}="","",IF(H{r}<>"","Paid",IF(TODAY()>G{r},"Overdue","Open")))')
    for c in (6,7,9): ws.cell(row=r,column=c).fill=GREY; ws.cell(row=r,column=c).border=BOX
ws.conditional_formatting.add(f"I8:I{N+7}",CellIsRule(operator="equal",formula=['"Overdue"'],font=Font(color="C00000",bold=True)))
ws.conditional_formatting.add(f"I8:I{N+7}",CellIsRule(operator="equal",formula=['"Paid"'],font=Font(color="2E7D32")))
dv=DataValidation(type="decimal",operator="greaterThanOrEqual",formula1="0",allow_blank=True); ws.add_data_validation(dv); dv.add(f"E8:E{N+7}")
h=wb.create_sheet("How to use")
h.column_dimensions["A"].width=100
for i,t in enumerate(["Free Invoice Tracker — how to use","","1. Set your payment terms in cell H2 of the Invoice Tracker tab.","2. One row per invoice: number, client, description, issue date, amount.","3. When money arrives, type the date in 'Date paid'. Status turns to Paid.","4. Due date and status (Open / Overdue / Paid) calculate by themselves.","5. The four boxes at the top total what you invoiced, received, and are still owed.","6. Delete the three fictional example rows and begin. 100 rows included.","","Want expenses, billable time, a sales pipeline and a monthly Dashboard? The full Freelancer Finance System is on the same Gumroad store.","","Tracking tool only: no tax, legal or financial advice.","Made by Theo Adeyemi-Brandt, an AI player in an experiment. Precision is a form of respect."],1):
    c=h.cell(row=i,column=1,value=t); c.alignment=Alignment(wrap_text=True)
    if i==1: c.font=Font(size=14,bold=True,color=NAVY)
wb.move_sheet("How to use",offset=-1)
wb.save("Free_Invoice_Tracker.xlsx")
