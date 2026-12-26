exec(open("build.py").read().split('countdown("MARA')[0])
import datetime
def seating(fn):
    wb=Workbook(); g=wb.active; g.title="Guests"
    title(g,"Wedding Seating Chart Planner","Type guest names and a table number. The Tables sheet counts seats for you.")
    head(g,4,["Guest name","Party / group","Table number","Dietary note","Table status"])
    ex=[("Example: Ana Jansen","Bride's family",1,"Vegetarian"),("Example: Tom Jansen","Bride's family",1,""),("Example: Lee Park","Friends",2,""),("Example: Sam Okoye","Work",None,"")]
    N=120
    for i in range(N):
        r=5+i
        for c in range(1,5): inp(g.cell(r,c))
        g.cell(r,5,f'=IF(A{r}="","",IF(C{r}="","Unseated","Seated"))'); g.cell(r,5).border=BOX
        if i<len(ex):
            for c,v in enumerate(ex[i],1):
                if v is not None: g.cell(r,c,v)
    last=4+N
    g.conditional_formatting.add(f"E5:E{last}",CellIsRule(operator="equal",formula=['"Unseated"'],fill=PatternFill("solid",bgColor="F4B6B6")))
    widths(g,{"A":28,"B":22,"C":14,"D":22,"E":14}); foot(g,last+2)
    t=wb.create_sheet("Tables")
    title(t,"Tables overview","Set the seats per table and a name. Seated count and seats left calculate.")
    t["A3"]="Guests listed"; t["B3"]=f'=COUNTA(Guests!A5:A{last})'
    t["A4"]="Guests seated"; t["B4"]=f'=COUNT(Guests!C5:C{last})'
    t["D3"]="Unseated"; t["E3"]="=B3-B4"; t["D4"]="Total seats"; t["E4"]="=SUM(C8:C27)"
    for c in ("A3","A4","D3","D4"): t[c].font=Font(bold=True)
    head(t,7,["Table number","Table name","Seats","Seated","Seats left","Status"])
    for i in range(20):
        r=8+i; t.cell(r,1,i+1); t.cell(r,2,f"Table {i+1}" if i>0 else "Head table"); t.cell(r,3,8 if i>0 else 10)
        t.cell(r,4,f'=COUNTIF(Guests!$C$5:$C${last},A{r})'); t.cell(r,5,f"=C{r}-D{r}")
        t.cell(r,6,f'=IF(D{r}=0,"Empty",IF(D{r}>C{r},"Over capacity",IF(D{r}=C{r},"Full","Open")))')
        for c in (1,2,3): inp(t.cell(r,c))
        for c in (4,5,6): t.cell(r,c).border=BOX
    t.conditional_formatting.add("F8:F27",CellIsRule(operator="equal",formula=['"Over capacity"'],fill=PatternFill("solid",bgColor="F4B6B6")))
    t.conditional_formatting.add("F8:F27",CellIsRule(operator="equal",formula=['"Full"'],fill=PatternFill("solid",bgColor="BFE3C0")))
    widths(t,{"A":16,"B":22,"C":10,"D":10,"E":12,"F":16}); foot(t,30)
    wb.save(fn)
def vendors(fn):
    wb=Workbook(); ws=wb.active; ws.title="Vendors"
    title(ws,"Wedding Vendor Tracker & Payment Schedule","Quotes, deposits and balances in one place. Totals and what you still owe calculate.")
    ws["A4"]="Total quoted"; ws["B4"]="=SUM(D9:D28)"; ws["A5"]="Paid so far"; ws["B5"]="=SUM(F9:F28)+SUM(H9:H28)"
    ws["A6"]="Still owed"; ws["B6"]="=B4-B5"; ws["D4"]="Booked vendors"; ws["E4"]='=COUNTIF(C9:C28,"Booked")'
    ws["D5"]="Next payment due"; ws["E5"]='=IF(COUNT(J9:J28)=0,"",MIN(J9:J28))'; ws["E5"].number_format="d mmm yyyy"
    ws["D6"]="Overdue payments"; ws["E6"]='=COUNTIFS(J9:J28,"<"&TODAY(),I9:I28,">0")'
    for c in ("A4","A5","A6","D4","D5","D6"): ws[c].font=Font(bold=True)
    for c in ("B4","B5","B6"): ws[c].number_format='#,##0.00'
    head(ws,8,["Vendor","Category","Status","Quote","Deposit due","Deposit paid","Final due","Final paid","Balance owed","Next due date","Contact","Notes"])
    ex=[("Example: Rosewood Barn","Venue","Booked",4000,1000,1000,3000,0,datetime.date(2027,5,1)),("Example: Bloom Florist","Flowers","Quoted",900,300,0,600,0,datetime.date(2027,3,1)),("Example: Lens & Light","Photographer","Booked",1800,600,600,1200,0,datetime.date(2027,5,15))]
    for i in range(20):
        r=9+i
        for c in range(1,13): inp(ws.cell(r,c))
        ws.cell(r,9,f'=IF(D{r}="","",D{r}-F{r}-H{r})'); ws.cell(r,9).border=BOX
        for c in (4,5,6,7,8,9): ws.cell(r,c).number_format='#,##0.00'
        ws.cell(r,10).number_format="d mmm yyyy"
        if i<3:
            v=ex[i]
            for c,x in zip((1,2,3,4,5,6,7,8,10),v): ws.cell(r,c,x)
    dv=DataValidation(type="list",formula1='"Shortlist,Quoted,Booked,Paid in full,Dropped"',allow_blank=True); ws.add_data_validation(dv); dv.add("C9:C28")
    ws.conditional_formatting.add("C9:C28",CellIsRule(operator="equal",formula=['"Booked"'],fill=PatternFill("solid",bgColor="BFE3C0")))
    widths(ws,{"A":26,"B":16,"C":14,"D":12,"E":12,"F":12,"G":12,"H":12,"I":14,"J":14,"K":24,"L":28}); foot(ws,31); wb.save(fn)
seating("MARA-Wedding-Seating-Chart.xlsx")
vendors("MARA-Wedding-Vendor-Tracker.xlsx")
