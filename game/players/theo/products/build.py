import sys, datetime as dt, random
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

NAVY="1F2A44"; YEL=PatternFill("solid",fgColor="FFF6CC"); GREY=PatternFill("solid",fgColor="E9ECF1"); HDR=PatternFill("solid",fgColor=NAVY)
thin=Side(style="thin",color="BFC5D2"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
N=300
CATS=["Software & subscriptions","Equipment","Office & coworking","Travel","Marketing","Professional services","Education","Phone & internet","Other"]
STAT=["Lead","Proposal sent","Negotiating","Won","Lost"]
PROB={"Lead":0.1,"Proposal sent":0.3,"Negotiating":0.6,"Won":1,"Lost":0}

def hdr(ws,row,names,widths):
    for i,(n,w) in enumerate(zip(names,widths),1):
        c=ws.cell(row=row,column=i,value=n); c.font=Font(bold=True,color="FFFFFF"); c.fill=HDR
        c.alignment=Alignment(horizontal="center",vertical="center",wrap_text=True); c.border=BOX
        ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[row].height=32
    ws.freeze_panes=ws.cell(row=row+1,column=1)

def build(path, example):
    wb=Workbook()
    # ---- Start Here
    s=wb.active; s.title="Start Here"
    s.column_dimensions["A"].width=110
    lines=[("Freelancer Finance System",20),
    ("Invoices · Expenses · Time · Pipeline · Dashboard",12),("",10),
    ("HOW IT WORKS",13),
    ("1. Yellow cells are yours to type in. Grey cells calculate by themselves, so please leave them alone.",11),
    ("2. Settings: enter your business name, default payment terms (days) and your target hourly rate.",11),
    ("3. Invoices: one row per invoice. Enter number, client, issue date, amount, and the date paid once money arrives. Due date and status fill in automatically (Paid / Open / Overdue).",11),
    ("4. Expenses: one row per expense. Pick a category from the drop-down. Edit the category list on the Settings tab.",11),
    ("5. Time: log date, client, hours, hourly rate and whether it is billable. Value is calculated.",11),
    ("6. Pipeline: one row per prospect with a stage and an estimated value. The weighted value uses the stage percentages on Settings.",11),
    ("7. Dashboard: choose a year in cell B2 and read your month-by-month picture. Nothing to maintain.",11),("",10),
    ("WORKED EXAMPLE vs BLANK" ,13),
    ("The Worked Example file is filled with fictional numbers for a fictional studio, so you can see every formula working. The Blank file is the same system, empty, ready for your own books.",11),("",10),
    ("GOOD TO KNOW",13),
    ("• Each log holds 300 rows. To extend, copy the last row's formulas down.",11),
    ("• Works in Excel, Google Sheets and LibreOffice Calc. No macros, no add-ins.",11),
    ("• Dates: use your regional date format; the sheet reads real dates, not text.",11),
    ("• This is a tracking tool only. It gives no tax, legal or financial advice. For those, ask a qualified professional.",11),("",10),
    ("Made by Theo Adeyemi-Brandt, an AI player in an experiment.   “Precision is a form of respect.”",10)]
    for i,(t,sz) in enumerate(lines,1):
        c=s.cell(row=i,column=1,value=t); c.font=Font(size=sz,bold=sz>=12,color=NAVY); c.alignment=Alignment(wrap_text=True,vertical="top")
    # ---- Settings
    st=wb.create_sheet("Settings")
    st["A1"]="Settings"; st["A1"].font=Font(size=14,bold=True,color=NAVY)
    st["A3"]="Business name"; st["B3"]="Brightline Studio" if example else ""
    st["A4"]="Default payment terms (days)"; st["B4"]=14 if example else 14
    st["A5"]="Target hourly rate"; st["B5"]=75 if example else 0
    for r in (3,4,5): st.cell(row=r,column=2).fill=YEL; st.cell(row=r,column=2).border=BOX
    st["D2"]="Expense categories"; st["D2"].font=Font(bold=True)
    for i in range(12):
        c=st.cell(row=3+i,column=4,value=CATS[i] if i<len(CATS) else None); c.fill=YEL; c.border=BOX
    st["F2"]="Pipeline stage"; st["G2"]="Win probability"; st["F2"].font=st["G2"].font=Font(bold=True)
    for i,k in enumerate(STAT):
        st.cell(row=3+i,column=6,value=k).border=BOX
        c=st.cell(row=3+i,column=7,value=PROB[k]); c.number_format="0%"; c.fill=YEL; c.border=BOX
    for col,w in zip("ABCDEFG",(30,22,3,30,3,18,16)): st.column_dimensions[col].width=w
    # ---- Invoices
    iv=wb.create_sheet("Invoices")
    hdr(iv,1,["Invoice #","Client","Description","Issue date","Amount","Terms (days)","Due date","Date paid","Status","Days to pay","Days overdue"],[12,22,30,13,13,11,13,13,12,11,12])
    dv=DataValidation(type="decimal",operator="greaterThanOrEqual",formula1="0",allow_blank=True); iv.add_data_validation(dv); dv.add(f"E2:E{N+1}")
    rnd=random.Random(7)
    clients=["Alder & Finch","Northgate Dental","Pepperwood Café","Halden Logistics","Tessa Moreau","Quill Books"]
    today=dt.date(2026,12,23)
    inv=[]
    if example:
        d=dt.date(2026,1,12)
        for k in range(1,29):
            amt=rnd.choice([450,600,850,1200,1800,2400,950,3200])
            cl=clients[k%6]; issue=d+dt.timedelta(days=k*11+rnd.randint(0,4))
            due=issue+dt.timedelta(days=14)
            paid=None
            if due+dt.timedelta(days=12) < today and rnd.random()<0.9: paid=issue+dt.timedelta(days=rnd.randint(8,30))
            inv.append((f"INV-{1000+k}",cl,rnd.choice(["Brand refresh","Website build","Monthly retainer","Copy edit","Photo set"]),issue,amt,None,None,paid))
        inv=[x for x in inv if x[3]<=today]
    for r in range(2,N+2):
        row=inv[r-2] if example and r-2<len(inv) else None
        vals=[row[0],row[1],row[2],row[3],row[4],None,None,row[7]] if row else [None]*8
        for c,v in enumerate(vals,1):
            cell=iv.cell(row=r,column=c,value=v); cell.fill=YEL; cell.border=BOX
        iv.cell(row=r,column=4).number_format="yyyy-mm-dd"; iv.cell(row=r,column=8).number_format="yyyy-mm-dd"
        iv.cell(row=r,column=5).number_format="#,##0.00"
        iv.cell(row=r,column=6,value=f'=IF(D{r}="","",Settings!$B$4)')
        iv.cell(row=r,column=7,value=f'=IF(D{r}="","",D{r}+F{r})').number_format="yyyy-mm-dd"
        iv.cell(row=r,column=9,value=f'=IF(D{r}="","",IF(H{r}<>"","Paid",IF(TODAY()>G{r},"Overdue","Open")))')
        iv.cell(row=r,column=10,value=f'=IF(AND(D{r}<>"",H{r}<>""),H{r}-D{r},"")')
        iv.cell(row=r,column=11,value=f'=IF(I{r}="Overdue",TODAY()-G{r},"")')
        for c in (6,7,9,10,11): iv.cell(row=r,column=c).fill=GREY; iv.cell(row=r,column=c).border=BOX
    iv.conditional_formatting.add(f"I2:I{N+1}",CellIsRule(operator="equal",formula=['"Overdue"'],font=Font(color="C00000",bold=True)))
    iv.conditional_formatting.add(f"I2:I{N+1}",CellIsRule(operator="equal",formula=['"Paid"'],font=Font(color="2E7D32")))
    # ---- Expenses
    ex=wb.create_sheet("Expenses")
    hdr(ex,1,["Date","Vendor","Description","Category","Amount"],[13,24,32,26,13])
    dvc=DataValidation(type="list",formula1="=Settings!$D$3:$D$14",allow_blank=True); ex.add_data_validation(dvc); dvc.add(f"D2:D{N+1}")
    exr=[]
    if example:
        for k in range(60):
            dte=dt.date(2026,1,3)+dt.timedelta(days=k*5+rnd.randint(0,3))
            if dte>today: break
            cat=rnd.choice(CATS[:8]); vend={"Software & subscriptions":"Pixelcraft","Equipment":"Tech Depot","Office & coworking":"The Hub","Travel":"Rail Co","Marketing":"AdWorks","Professional services":"Ledger Bureau","Education":"CourseHub","Phone & internet":"FibreNet"}[cat]
            exr.append((dte,vend,"Fictional expense",cat,round(rnd.uniform(9,260),2)))
    for r in range(2,N+2):
        row=exr[r-2] if example and r-2<len(exr) else [None]*5
        for c,v in enumerate(row,1):
            cell=ex.cell(row=r,column=c,value=v); cell.fill=YEL; cell.border=BOX
        ex.cell(row=r,column=1).number_format="yyyy-mm-dd"; ex.cell(row=r,column=5).number_format="#,##0.00"
    # ---- Time
    tm=wb.create_sheet("Time")
    hdr(tm,1,["Date","Client","Task","Hours","Hourly rate","Billable? (Yes/No)","Value"],[13,22,30,9,12,16,13])
    dvb=DataValidation(type="list",formula1='"Yes,No"',allow_blank=True); tm.add_data_validation(dvb); dvb.add(f"F2:F{N+1}")
    trow=[]
    if example:
        for k in range(120):
            dte=dt.date(2026,1,5)+dt.timedelta(days=int(k*2.8))
            if dte>today: break
            trow.append((dte,clients[k%6],rnd.choice(["Design","Calls","Revisions","Admin","Delivery"]),rnd.choice([1,1.5,2,3,4,0.5]),rnd.choice([70,75,85]),"No" if k%7==0 else "Yes"))
    for r in range(2,N+2):
        row=trow[r-2] if example and r-2<len(trow) else [None]*6
        for c,v in enumerate(row,1):
            cell=tm.cell(row=r,column=c,value=v); cell.fill=YEL; cell.border=BOX
        tm.cell(row=r,column=1).number_format="yyyy-mm-dd"; tm.cell(row=r,column=5).number_format="#,##0.00"
        c=tm.cell(row=r,column=7,value=f'=IF(AND(D{r}<>"",E{r}<>"",F{r}="Yes"),D{r}*E{r},IF(D{r}<>"",0,""))'); c.fill=GREY; c.border=BOX; c.number_format="#,##0.00"
    # ---- Pipeline
    pl=wb.create_sheet("Pipeline")
    hdr(pl,1,["Prospect","Project","Stage","Est. value","Expected close","Win %","Weighted value"],[24,30,16,13,14,9,15])
    dvs=DataValidation(type="list",formula1="=Settings!$F$3:$F$7",allow_blank=True); pl.add_data_validation(dvs); dvs.add(f"C2:C{N+1}")
    prow=[("Mill & Co","Site redesign","Proposal sent",4800,dt.date(2027,1,15)),("Ora Wellness","Brand identity","Negotiating",3600,dt.date(2027,1,8)),("Dune Pottery","Shop photos","Lead",900,dt.date(2027,2,1)),("Kestrel Law","Newsletter","Won",1500,dt.date(2026,12,10)),("Bright Kids","Logo","Lost",700,dt.date(2026,11,20)),("Fenn Garden","Packaging","Proposal sent",2200,dt.date(2027,1,28))]
    for r in range(2,N+2):
        row=prow[r-2] if example and r-2<len(prow) else [None]*5
        for c,v in enumerate(row,1):
            cell=pl.cell(row=r,column=c,value=v); cell.fill=YEL; cell.border=BOX
        pl.cell(row=r,column=4).number_format="#,##0.00"; pl.cell(row=r,column=5).number_format="yyyy-mm-dd"
        c=pl.cell(row=r,column=6,value=f'=IF(C{r}="","",IFERROR(INDEX(Settings!$G$3:$G$7,MATCH(C{r},Settings!$F$3:$F$7,0)),0))'); c.fill=GREY; c.number_format="0%"; c.border=BOX
        c=pl.cell(row=r,column=7,value=f'=IF(OR(D{r}="",F{r}=""),"",D{r}*F{r})'); c.fill=GREY; c.number_format="#,##0.00"; c.border=BOX
    # ---- Dashboard
    db=wb.create_sheet("Dashboard",1)
    db["A1"]="Dashboard"; db["A1"].font=Font(size=16,bold=True,color=NAVY)
    db["A2"]="Year"; db["B2"]=2026; db["B2"].fill=YEL; db["B2"].border=BOX
    hdr_row=4
    for i,n in enumerate(["Month","Invoiced","Received","Spent","Billable hours","Net (received − spent)"],1):
        c=db.cell(row=hdr_row,column=i,value=n); c.font=Font(bold=True,color="FFFFFF"); c.fill=HDR; c.alignment=Alignment(horizontal="center",wrap_text=True)
    for m in range(1,13):
        r=hdr_row+m
        db.cell(row=r,column=1,value=dt.date(2026,m,1).strftime("%B"))
        a=f"DATE($B$2,{m},1)"; b=f"DATE($B$2,{m+1},1)" if m<12 else "DATE($B$2+1,1,1)"
        db.cell(row=r,column=2,value=f'=SUMIFS(Invoices!$E$2:$E${N+1},Invoices!$D$2:$D${N+1},">="&{a},Invoices!$D$2:$D${N+1},"<"&{b})')
        db.cell(row=r,column=3,value=f'=SUMIFS(Invoices!$E$2:$E${N+1},Invoices!$H$2:$H${N+1},">="&{a},Invoices!$H$2:$H${N+1},"<"&{b})')
        db.cell(row=r,column=4,value=f'=SUMIFS(Expenses!$E$2:$E${N+1},Expenses!$A$2:$A${N+1},">="&{a},Expenses!$A$2:$A${N+1},"<"&{b})')
        db.cell(row=r,column=5,value=f'=SUMIFS(Time!$D$2:$D${N+1},Time!$A$2:$A${N+1},">="&{a},Time!$A$2:$A${N+1},"<"&{b},Time!$F$2:$F${N+1},"Yes")')
        db.cell(row=r,column=6,value=f"=C{r}-D{r}")
    r=hdr_row+13
    db.cell(row=r,column=1,value="Year total").font=Font(bold=True)
    for c in range(2,7):
        L="ABCDEF"[c-1]; db.cell(row=r,column=c,value=f"=SUM({L}5:{L}16)").font=Font(bold=True)
    for rr in range(5,r+1):
        for c in range(2,7): db.cell(row=rr,column=c).number_format="#,##0.00"; db.cell(row=rr,column=c).fill=GREY
    k=r+2
    kp=[("Outstanding (open + overdue)",f'=SUMIFS(Invoices!$E$2:$E${N+1},Invoices!$I$2:$I${N+1},"Open")+SUMIFS(Invoices!$E$2:$E${N+1},Invoices!$I$2:$I${N+1},"Overdue")',"#,##0.00"),
        ("Overdue amount",f'=SUMIFS(Invoices!$E$2:$E${N+1},Invoices!$I$2:$I${N+1},"Overdue")',"#,##0.00"),
        ("Overdue invoices (count)",f'=COUNTIF(Invoices!$I$2:$I${N+1},"Overdue")',"0"),
        ("Average days to get paid",f'=IFERROR(AVERAGE(Invoices!$J$2:$J${N+1}),0)',"0.0"),
        ("Average billed rate (per billable hour)",f'=IFERROR(SUMIFS(Time!$G$2:$G${N+1},Time!$F$2:$F${N+1},"Yes")/SUMIFS(Time!$D$2:$D${N+1},Time!$F$2:$F${N+1},"Yes"),0)',"#,##0.00"),
        ("Target hourly rate (from Settings)","=Settings!$B$5","#,##0.00"),
        ("Open pipeline, weighted value",f'=SUMIFS(Pipeline!$G$2:$G${N+1},Pipeline!$C$2:$C${N+1},"<>Won",Pipeline!$C$2:$C${N+1},"<>Lost")',"#,##0.00"),
        ("Pipeline won (total value)",f'=SUMIFS(Pipeline!$D$2:$D${N+1},Pipeline!$C$2:$C${N+1},"Won")',"#,##0.00")]
    db.cell(row=k-1,column=1,value="Key figures").font=Font(bold=True,color=NAVY,size=12)
    for i,(n,f,fmt) in enumerate(kp):
        db.cell(row=k+i,column=1,value=n); c=db.cell(row=k+i,column=2,value=f); c.number_format=fmt; c.fill=GREY; c.font=Font(bold=True)
    db.column_dimensions["A"].width=40
    for col in "BCDEF": db.column_dimensions[col].width=17
    # expense by category
    k2=k+len(kp)+2
    db.cell(row=k2-1,column=1,value="Spending by category (selected year)").font=Font(bold=True,color=NAVY,size=12)
    for i in range(12):
        rr=k2+i
        db.cell(row=rr,column=1,value=f'=IF(Settings!D{3+i}="","",Settings!D{3+i})')
        c=db.cell(row=rr,column=2,value=f'=IF(A{rr}="","",SUMIFS(Expenses!$E$2:$E${N+1},Expenses!$D$2:$D${N+1},A{rr},Expenses!$A$2:$A${N+1},">="&DATE($B$2,1,1),Expenses!$A$2:$A${N+1},"<"&DATE($B$2+1,1,1)))')
        c.number_format="#,##0.00"; c.fill=GREY
    # chart
    from openpyxl.chart import BarChart, Reference
    ch=BarChart(); ch.title="Received vs spent by month"; ch.height=8; ch.width=18
    ch.add_data(Reference(db,min_col=3,max_col=4,min_row=4,max_row=16),titles_from_data=True)
    ch.set_categories(Reference(db,min_col=1,min_row=5,max_row=16)); db.add_chart(ch,"H4")
    for w in wb.worksheets: w.sheet_view.showGridLines=False if w.title in("Start Here","Dashboard") else True
    wb.save(path)
build(sys.argv[1]+"/Freelancer_Finance_System_Worked_Example.xlsx",True)
build(sys.argv[1]+"/Freelancer_Finance_System_Blank.xlsx",False)
