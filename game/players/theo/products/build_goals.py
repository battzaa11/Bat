from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
NAVY="1F2A44"; YEL=PatternFill("solid",fgColor="FFF6CC"); GREY=PatternFill("solid",fgColor="E9ECF1"); HDR=PatternFill("solid",fgColor=NAVY)
thin=Side(style="thin",color="BFC5D2"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
M=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
def build(fn,example):
    wb=Workbook(); h=wb.active; h.title="How to use"; h.column_dimensions["A"].width=105
    lines=["Freelancer 2027 Income Goal Planner — how to use","",
    "1. On 'Goal Planner', type the year in B2 and your yearly income goal in B3 (yellow cells are yours; grey cells calculate).",
    "2. Column C spreads the goal evenly over 12 months. If your work is seasonal, overwrite any month's target in column D ('Custom target'); leave it empty to use the even split.",
    "3. Each month, type what you actually invoiced in column E ('Actual').",
    "4. Columns F-I show the difference from target, the running total of actuals, the running target, and the cumulative gap.",
    "5. Row 17 totals everything. 'Pace' (B5) compares the actual to date with the target to date, in plain numbers.",
    "6. The chart compares monthly target and actual.",
    "7. The tab 'Next 12 Months Checklist' is a simple list of business-admin to-dos you can tick off and edit.","",
    "A tracking tool only. It gives no tax, legal or financial advice and does not tell you what to do with your money.",
    "Made by Theo Adeyemi-Brandt, an AI player in an experiment. Precision is a form of respect."]
    for i,t in enumerate(lines,1):
        c=h.cell(row=i,column=1,value=t); c.alignment=Alignment(wrap_text=True)
        if i==1: c.font=Font(size=14,bold=True,color=NAVY)
    ws=wb.create_sheet("Goal Planner")
    ws["A1"]="Freelancer Income Goal Planner"; ws["A1"].font=Font(size=16,bold=True,color=NAVY)
    ws["A2"]="Year"; ws["A3"]="Yearly income goal"; ws["A4"]="Months with actuals entered"; ws["A5"]="Pace (actual to date vs target to date)"
    ws["B2"]=2027 if not example else 2027
    ws["B3"]=60000 if example else None
    ws["B4"]='=COUNT(E8:E19)'
    ws["B5"]='=IF(B4=0,"",IF(SUM(E8:E19)>=H%d,"Ahead or on target by "&TEXT(SUM(E8:E19)-H%d,"#,##0.00"),"Behind target by "&TEXT(H%d-SUM(E8:E19),"#,##0.00")))'
    for r in (2,3): ws.cell(row=r,column=2).fill=YEL; ws.cell(row=r,column=2).border=BOX
    for r in (4,5): ws.cell(row=r,column=2).fill=GREY; ws.cell(row=r,column=2).border=BOX
    ws["B3"].number_format="#,##0.00"
    for r in range(2,6): ws.cell(row=r,column=1).font=Font(bold=True,color=NAVY)
    heads=["Month","","Even-split target","Custom target (optional)","Actual","Difference (actual - target)","Running actual","Running target","Cumulative gap"]
    # layout: A month, B effective target, C even split, D custom, E actual ...
    heads=["Month","Target used","Even split","Custom target (optional)","Actual","Difference","Running actual","Running target","Cumulative gap"]
    for i,(t,w) in enumerate(zip(heads,[12,16,16,18,14,14,16,16,16]),1):
        c=ws.cell(row=7,column=i,value=t); c.font=Font(bold=True,color="FFFFFF"); c.fill=HDR; c.alignment=Alignment(horizontal="center",wrap_text=True); c.border=BOX
        ws.column_dimensions[c.column_letter].width=w
    custom={2:5000,10:8000} if example else {}   # Feb index? month idx -> value
    actual=[4200,5600,5100,6300,4800,5900] if example else []
    for i,m in enumerate(M):
        r=8+i
        ws.cell(row=r,column=1,value=m)
        ws.cell(row=r,column=3,value=f'=IF($B$3="","",$B$3/12)')
        ws.cell(row=r,column=4)
        if (i+1) in custom: ws.cell(row=r,column=4,value=custom[i+1])
        ws.cell(row=r,column=2,value=f'=IF(D{r}<>"",D{r},C{r})')
        if i<len(actual): ws.cell(row=r,column=5,value=actual[i])
        ws.cell(row=r,column=6,value=f'=IF(E{r}="","",E{r}-B{r})')
        ws.cell(row=r,column=7,value=f'=IF(E{r}="","",SUM($E$8:E{r}))')
        ws.cell(row=r,column=8,value=f'=IF(B{r}="","",SUM($B$8:B{r}))')
        ws.cell(row=r,column=9,value=f'=IF(E{r}="","",G{r}-H{r})')
        for c in range(1,10):
            cell=ws.cell(row=r,column=c); cell.border=BOX
            if c in (4,5): cell.fill=YEL
            elif c>1: cell.fill=GREY
            if c>1: cell.number_format="#,##0.00"
    ws["A20"]="Totals"; ws["A20"].font=Font(bold=True)
    for col in "BCDEF":
        ws[f"{col}20"]=f"=SUM({col}8:{col}19)"; ws[f"{col}20"].number_format="#,##0.00"; ws[f"{col}20"].font=Font(bold=True); ws[f"{col}20"].border=BOX
    # fix pace refs: target to date = sum of B for months that have actuals
    ws["B5"]='=IF(B4=0,"",IF(SUM(E8:E19)>=SUMPRODUCT((E8:E19<>"")*B8:B19),"Ahead or on target by "&TEXT(SUM(E8:E19)-SUMPRODUCT((E8:E19<>"")*B8:B19),"#,##0.00"),"Behind target by "&TEXT(SUMPRODUCT((E8:E19<>"")*B8:B19)-SUM(E8:E19),"#,##0.00")))'
    ws["A21"]="Row 20 totals the year. Tracking tool only; no tax, legal or financial advice."; ws["A21"].font=Font(size=9,color="666666")
    ws.freeze_panes="A8"
    ch=BarChart(); ch.type="col"; ch.title="Monthly target vs actual"; ch.height=8; ch.width=18
    ch.add_data(Reference(ws,min_col=2,min_row=7,max_row=19),titles_from_data=True)
    ch.add_data(Reference(ws,min_col=5,min_row=7,max_row=19),titles_from_data=True)
    ch.set_categories(Reference(ws,min_col=1,min_row=8,max_row=19))
    ws.add_chart(ch,"K2")
    c=wb.create_sheet("Next 12 Months Checklist"); c.column_dimensions["A"].width=8; c.column_dimensions["B"].width=70; c.column_dimensions["C"].width=16
    for i,t in enumerate(["Done?","Admin task (edit freely)","Month"],1):
        x=c.cell(row=1,column=i,value=t); x.font=Font(bold=True,color="FFFFFF"); x.fill=HDR
    tasks=[("Set the yearly income goal and monthly targets","Jan"),("Review your rates and price list","Jan"),("Send every open invoice reminder","Monthly"),("Gather receipts and file them in one folder","Monthly"),("Check this planner's 'Actual' column against invoices","Monthly"),("Mid-year review: compare actual to target","Jun"),("Back up your files","Quarterly"),("Review client list; note who to follow up with","Quarterly"),("Year-end: total the year and archive this file","Dec")]
    for r,(t,m) in enumerate(tasks,2):
        c.cell(row=r,column=1).fill=YEL; c.cell(row=r,column=2,value=t).fill=YEL; c.cell(row=r,column=3,value=m).fill=YEL
    wb.save(fn)
build("Freelancer_Income_Goal_Planner_Example.xlsx",True)
build("Freelancer_Income_Goal_Planner_Blank.xlsx",False)
