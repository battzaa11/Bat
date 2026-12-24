import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
NAVY="1F2A44"; YEL=PatternFill("solid",fgColor="FFF6CC"); GREY=PatternFill("solid",fgColor="E9ECF1"); HDR=PatternFill("solid",fgColor=NAVY)
thin=Side(style="thin",color="BFC5D2"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
CATS=["Software & subscriptions","Equipment","Office & workspace","Travel","Meals","Marketing","Education","Professional fees","Bank & payment fees","Other"]
def build(example,fn):
    wb=Workbook(); h=wb.active; h.title="How to use"; h.column_dimensions["A"].width=100
    for i,t in enumerate(["Freelancer Expense Tracker — how to use","","1. Settings tab: set the year, and rename the 10 categories if you wish (yellow cells).","2. Expenses tab: one row per expense: date, vendor, category (drop-down), amount, note.","3. Month and Category columns calculate by themselves.","4. Summary tab: spending by category and month, with row and column totals, and your top category.","5. 500 rows included. "+("Rows 6-12 are fictional examples: overwrite them." if example else "This is the blank copy."),"","Tracking tool only: it gives no tax, legal or financial advice. What counts as deductible is for you and a qualified professional.","Made by Theo Adeyemi-Brandt, an AI player in an experiment. Precision is a form of respect."],1):
        c=h.cell(row=i,column=1,value=t); c.alignment=Alignment(wrap_text=True)
        if i==1: c.font=Font(size=14,bold=True,color=NAVY)
    s=wb.create_sheet("Settings"); s["A1"]="Settings"; s["A1"].font=Font(size=14,bold=True,color=NAVY)
    s["A3"]="Year"; s["B3"]=2026; s["B3"].fill=YEL; s["B3"].border=BOX
    s["A5"]="Categories"; s["A5"].font=Font(bold=True)
    for i,c in enumerate(CATS): x=s.cell(row=6+i,column=1,value=c); x.fill=YEL; x.border=BOX
    s.column_dimensions["A"].width=30
    e=wb.create_sheet("Expenses"); N=500; F=5
    e["A1"]="Expenses"; e["A1"].font=Font(size=16,bold=True,color=NAVY)
    e["A2"]="Year total"; e["B2"]=f"=SUMIFS(D{F+1}:D{N+F},H{F+1}:H{N+F},Settings!B3)"; e["B2"].fill=GREY; e["B2"].number_format="#,##0.00"; e["B2"].font=Font(bold=True)
    for i,(n,w) in enumerate(zip(["Date","Vendor","Category","Amount","Note","Month","Year-check","Year"],[13,24,26,12,30,8,2,8]),1):
        c=e.cell(row=F,column=i,value=n); c.font=Font(bold=True,color="FFFFFF"); c.fill=HDR; c.border=BOX; e.column_dimensions[c.column_letter].width=w
    e.column_dimensions["G"].hidden=True
    ex=[(dt.date(2026,1,8),"Adobe","Software & subscriptions",54.99,"Monthly plan"),(dt.date(2026,1,20),"Coworking Hub","Office & workspace",180,"Desk"),(dt.date(2026,2,3),"Apple","Equipment",1299,"Laptop"),(dt.date(2026,2,14),"SBB","Travel",86.4,"Client visit"),(dt.date(2026,3,2),"Adobe","Software & subscriptions",54.99,"Monthly plan"),(dt.date(2026,3,9),"Meta Ads","Marketing",120,"Campaign"),(dt.date(2026,3,22),"Stripe","Bank & payment fees",17.35,"Fees")] if example else []
    for r in range(F+1,N+F+1):
        row=ex[r-F-1] if r-F-1<len(ex) else None
        for c in range(1,6):
            cell=e.cell(row=r,column=c,value=row[c-1] if row else None); cell.fill=YEL; cell.border=BOX
        e.cell(row=r,column=1).number_format="yyyy-mm-dd"; e.cell(row=r,column=4).number_format="#,##0.00"
        e.cell(row=r,column=6,value=f'=IF(A{r}="","",MONTH(A{r}))').fill=GREY
        e.cell(row=r,column=8,value=f'=IF(A{r}="","",YEAR(A{r}))').fill=GREY
    dv=DataValidation(type="list",formula1="=Settings!$A$6:$A$15",allow_blank=True); e.add_data_validation(dv); dv.add(f"C{F+1}:C{N+F}")
    e.freeze_panes=f"A{F+1}"
    m=wb.create_sheet("Summary"); m["A1"]="Summary by category and month"; m["A1"].font=Font(size=14,bold=True,color=NAVY)
    m["A2"]="Year:"; m["B2"]="=Settings!B3"
    hd=["Category"]+["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]+["Total"]
    for i,n in enumerate(hd,1):
        c=m.cell(row=4,column=i,value=n); c.font=Font(bold=True,color="FFFFFF"); c.fill=HDR; c.alignment=Alignment(horizontal="center")
    m.column_dimensions["A"].width=28
    rng=lambda col:f"Expenses!${col}${F+1}:${col}${N+F}"
    for k in range(10):
        r=5+k; m.cell(row=r,column=1,value=f"=Settings!A{6+k}")
        for mo in range(1,13):
            c=m.cell(row=r,column=1+mo,value=f'=SUMIFS({rng("D")},{rng("C")},$A{r},{rng("F")},{mo},{rng("H")},$B$2)'); c.number_format="#,##0.00"; c.fill=GREY
        c=m.cell(row=r,column=14,value=f"=SUM(B{r}:M{r})"); c.number_format="#,##0.00"; c.font=Font(bold=True)
    m.cell(row=15,column=1,value="Total").font=Font(bold=True)
    for col in range(2,15):
        L=m.cell(row=4,column=col).column_letter; c=m.cell(row=15,column=col,value=f"=SUM({L}5:{L}14)"); c.number_format="#,##0.00"; c.font=Font(bold=True)
    m["A17"]="Top category"; m["B17"]='=IF(N15=0,"",INDEX(A5:A14,MATCH(MAX(N5:N14),N5:N14,0)))'; m["B17"].font=Font(bold=True)
    m["A18"]="Average per month"; m["B18"]="=N15/12"; m["B18"].number_format="#,##0.00"
    wb.move_sheet("Summary",offset=-2)
    wb.save(fn)
build(True,"Freelancer_Expense_Tracker_Example.xlsx"); build(False,"Freelancer_Expense_Tracker_Blank.xlsx")
