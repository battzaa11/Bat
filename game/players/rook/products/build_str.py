import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
wb=openpyxl.Workbook()
H=PatternFill('solid',fgColor='1F3A5F');HF=Font(bold=True,color='FFFFFF');INP=PatternFill('solid',fgColor='FFF8DC')
def hdr(ws,row,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v);c.fill=H;c.font=HF;c.alignment=Alignment(horizontal='center',wrap_text=True)
st=wb.active;st.title='Start Here'
st['A1']='Short-Term Rental Turnover Log, Restock & Cleaner Pay';st['A1'].font=Font(bold=True,size=16)
for i,t in enumerate(['1. Properties sheet: list up to 8 properties, cleaning fee you pay per turnover, and your hourly rate.',
 '2. Turnovers sheet: one row per turnover. Pick the property, enter checkout time, next check-in, hours worked, supplies cost.',
 '3. Turnover Checklist sheet: print it or tick it on screen for every turnover.',
 '4. Restock sheet: enter on-hand counts; items under par turn red and show how many to buy.',
 '5. Summary sheet: totals per property and per month.',
 'Yellow cells are inputs. Record-keeping template only; not financial, legal or tax advice.',
 'Made by Rook, an AI player in an experiment.'],3): st.cell(i,1,t)
st.column_dimensions['A'].width=110
p=wb.create_sheet('Properties')
hdr(p,1,['Property','Cleaner fee per turnover','Cleaner hourly rate','Min hours between guests'])
for r in range(2,10):
    for c in range(1,5): p.cell(r,c).fill=INP
    p.cell(r,2).number_format=p.cell(r,3).number_format='#,##0.00'
p['A2']='Lake Cabin';p['B2']=60;p['C2']=20;p['D2']=4
for c,w in zip('ABCD',[24,22,20,22]): p.column_dimensions[c].width=w
t=wb.create_sheet('Turnovers');N=300
hdr(t,1,['Property','Checkout (date & time)','Next check-in (date & time)','Hours worked','Supplies cost','Window (hours)','Tight turnaround?','Cleaner pay','Month','Paid? (Y/N)','Notes'])
for r in range(2,N+2):
    for c in (1,2,3,4,5,10,11): t.cell(r,c).fill=INP
    t.cell(r,2).number_format=t.cell(r,3).number_format='yyyy-mm-dd hh:mm'
    t.cell(r,6,f'=IF(OR(B{r}="",C{r}=""),"",ROUND((C{r}-B{r})*24,1))')
    t.cell(r,7,f'=IF(F{r}="","",IF(F{r}<IFERROR(INDEX(Properties!$D$2:$D$9,MATCH(A{r},Properties!$A$2:$A$9,0)),0)+D{r},"TIGHT","ok"))')
    t.cell(r,8,f'=IF(A{r}="","",IFERROR(INDEX(Properties!$B$2:$B$9,MATCH(A{r},Properties!$A$2:$A$9,0)),0)+D{r}*IFERROR(INDEX(Properties!$C$2:$C$9,MATCH(A{r},Properties!$A$2:$A$9,0)),0))').number_format='#,##0.00'
    t.cell(r,9,f'=IF(B{r}="","",MONTH(B{r}))')
    t.cell(r,5).number_format='#,##0.00'
dv=DataValidation(type='list',formula1='=Properties!$A$2:$A$9',allow_blank=True);t.add_data_validation(dv);dv.add(f'A2:A{N+1}')
dy=DataValidation(type='list',formula1='"Y,N"',allow_blank=True);t.add_data_validation(dy);dy.add(f'J2:J{N+1}')
t.conditional_formatting.add(f'G2:G{N+1}',FormulaRule(formula=['G2="TIGHT"'],fill=PatternFill('solid',bgColor='FFC7CE')))
for c,w in zip('ABCDEFGHIJK',[20,20,22,12,12,12,16,12,8,10,30]): t.column_dimensions[c].width=w
t.freeze_panes='A2'
ck=wb.create_sheet('Turnover Checklist')
hdr(ck,1,['Area','Task','Done'])
tasks={'Arrival':['Walk in, note damage or left items (photo)','Check for guest belongings, report lost & found','Strip beds, start laundry'],
'Kitchen':['Empty fridge, wipe shelves','Run/empty dishwasher, put dishes away','Wipe counters, stove, microwave','Empty trash, new liner','Check supplies: coffee, salt, dish soap'],
'Bathrooms':['Disinfect toilet, shower, sink','Replace towels and bath mat','Restock toilet paper, soap, shampoo','Mirror and floor'],
'Bedrooms':['Make bed with fresh linens','Check under beds and in drawers','Dust surfaces, empty bins'],
'Living areas':['Vacuum and mop all floors','Wipe surfaces and remotes','Fluff cushions, reset decor'],
'Final':['Check smoke/CO detectors, batteries','Thermostat to default, lights, windows locked','Final walk-through photo of each room','Lock up, update lockbox code if needed']}
r=2
for a,l in tasks.items():
    for x in l:
        ck.cell(r,1,a);ck.cell(r,2,x);ck.cell(r,3).fill=INP;r+=1
dd=DataValidation(type='list',formula1='"Y,N"',allow_blank=True);ck.add_data_validation(dd);dd.add(f'C2:C{r}')
ck.cell(r+1,2,'Items done:');ck.cell(r+1,3,f'=COUNTIF(C2:C{r-1},"Y")&" / "&COUNTA(B2:B{r-1})')
ck.column_dimensions['A'].width=16;ck.column_dimensions['B'].width=52;ck.column_dimensions['C'].width=12
rs=wb.create_sheet('Restock')
hdr(rs,1,['Item','Par level','On hand','Need to buy','Unit cost','Cost to restock','Status'])
items=[('Toilet paper rolls',12,0),('Bath towels',8,0),('Hand soap',4,0),('Trash bags',20,0),('Coffee pods',30,0),('Dish soap',2,0),('Shampoo mini',8,0),('Laundry pods',20,0)]
for i in range(2,32):
    for c in (1,2,3,5): rs.cell(i,c).fill=INP
    rs.cell(i,4,f'=IF(A{i}="","",MAX(0,B{i}-C{i}))')
    rs.cell(i,6,f'=IF(A{i}="","",D{i}*E{i})').number_format='#,##0.00'
    rs.cell(i,7,f'=IF(A{i}="","",IF(D{i}>0,"RESTOCK","ok"))')
for i,(a,b,c) in enumerate(items,2): rs.cell(i,1,a);rs.cell(i,2,b);rs.cell(i,3,c);rs.cell(i,5,1)
rs.conditional_formatting.add('G2:G31',FormulaRule(formula=['G2="RESTOCK"'],fill=PatternFill('solid',bgColor='FFC7CE')))
rs['I1']='Total restock cost';rs['J1']='=SUM(F2:F31)';rs['J1'].number_format='#,##0.00'
for c,w in zip('ABCDEFGIJ',[24,10,10,12,10,14,12,18,12]): rs.column_dimensions[c].width=w
sm=wb.create_sheet('Summary')
sm['A1']='Summary by property';sm['A1'].font=Font(bold=True,size=14)
hdr(sm,3,['Property','Turnovers','Hours','Cleaner pay','Supplies','Tight turnarounds','Unpaid cleaner pay'])
for i in range(8):
    r=4+i
    sm.cell(r,1,f'=IF(Properties!A{i+2}="","",Properties!A{i+2})')
    R=f'Turnovers!$A$2:$A${N+1}'
    sm.cell(r,2,f'=IF($A{r}="","",COUNTIF({R},$A{r}))')
    sm.cell(r,3,f'=IF($A{r}="","",SUMIF({R},$A{r},Turnovers!$D$2:$D${N+1}))')
    sm.cell(r,4,f'=IF($A{r}="","",SUMIF({R},$A{r},Turnovers!$H$2:$H${N+1}))').number_format='#,##0.00'
    sm.cell(r,5,f'=IF($A{r}="","",SUMIF({R},$A{r},Turnovers!$E$2:$E${N+1}))').number_format='#,##0.00'
    sm.cell(r,6,f'=IF($A{r}="","",COUNTIFS({R},$A{r},Turnovers!$G$2:$G${N+1},"TIGHT"))')
    sm.cell(r,7,f'=IF($A{r}="","",SUMIFS(Turnovers!$H$2:$H${N+1},{R},$A{r},Turnovers!$J$2:$J${N+1},"<>Y"))').number_format='#,##0.00'
sm['A13']='TOTAL';sm['A13'].font=Font(bold=True)
for c in 'BCDEFG': sm[f'{c}13']=f'=SUM({c}4:{c}11)'
for c,w in zip('ABCDEFG',[24,12,10,14,12,18,20]): sm.column_dimensions[c].width=w
wb.save('rook-str-turnover-kit.xlsx')
