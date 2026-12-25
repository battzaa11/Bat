import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
wb=openpyxl.Workbook()
H=PatternFill('solid',fgColor='1F3A5F');HF=Font(bold=True,color='FFFFFF');INP=PatternFill('solid',fgColor='FFF8DC')
def hdr(ws,row,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v);c.fill=H;c.font=HF;c.alignment=Alignment(horizontal='center',wrap_text=True)
s=wb.active;s.title='Setup'
s['A1']='Rental Income & Expense Tracker 2027 - Setup';s['A1'].font=Font(bold=True,size=16)
s['A2']='Yellow cells are yours. List your properties. Record-keeping template only; not financial, legal or tax advice.'
hdr(s,4,['Property'])
for r in range(5,15): s.cell(r,1).fill=INP
s['A5']='Property A';s['A6']='Property B'
s['C4']='Expense categories';s['C4'].font=Font(bold=True)
cats=['Mortgage interest','Repairs','Utilities','Insurance','Property tax','Management / fees','Cleaning','Supplies','Advertising','Other']
for i,v in enumerate(cats,5): s.cell(i,3,v)
s['E4']='Income types';s['E4'].font=Font(bold=True)
for i,v in enumerate(['Rent','Deposit retained','Late fee','Other income'],5): s.cell(i,5,v)
s.column_dimensions['A'].width=22;s.column_dimensions['C'].width=22;s.column_dimensions['E'].width=18
N=500
inc=wb.create_sheet('Income')
hdr(inc,1,['Date','Property','Type','Amount','Note','Month (auto)'])
exp=wb.create_sheet('Expenses')
hdr(exp,1,['Date','Property','Category','Amount','Vendor / note','Month (auto)'])
for ws in (inc,exp):
    for r in range(2,N+2):
        ws.cell(r,6,f'=IF(A{r}="","",MONTH(A{r}))');ws.cell(r,1).number_format='yyyy-mm-dd';ws.cell(r,4).number_format='#,##0.00'
        for c in range(1,6): ws.cell(r,c).fill=INP
    for col,w in zip('ABCDEF',[13,18,20,13,28,12]): ws.column_dimensions[col].width=w
    ws.freeze_panes='A2'
def dv(ws,f,col):
    d=DataValidation(type='list',formula1=f,allow_blank=True);ws.add_data_validation(d);d.add(f'{col}2:{col}{N+1}')
dv(inc,'=Setup!$A$5:$A$14','B');dv(inc,'=Setup!$E$5:$E$8','C');dv(exp,'=Setup!$A$5:$A$14','B');dv(exp,'=Setup!$C$5:$C$14','C')
import datetime as dt
for i,(m,p,t,a) in enumerate([(1,'Property A','Rent',1200),(1,'Property B','Rent',950),(2,'Property A','Rent',1200),(2,'Property B','Rent',950),(3,'Property A','Rent',1200)],2):
    inc.cell(i,1,dt.date(2027,m,1));inc.cell(i,2,p);inc.cell(i,3,t);inc.cell(i,4,a)
for i,(m,p,c,a,n) in enumerate([(1,'Property A','Repairs',180,'Plumber'),(2,'Property B','Insurance',95,'Annual share'),(2,'Property A','Utilities',60,'Water'),(3,'Property B','Repairs',240,'Boiler service')],2):
    exp.cell(i,1,dt.date(2027,m,12));exp.cell(i,2,p);exp.cell(i,3,c);exp.cell(i,4,a);exp.cell(i,5,n)
d=wb.create_sheet('Monthly')
d['A1']='Monthly Income, Expenses and Net';d['A1'].font=Font(bold=True,size=16)
hdr(d,3,['Month','Income','Expenses','Net','Running net'])
mn=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
for i in range(12):
    r=4+i;d.cell(r,1,mn[i])
    d.cell(r,2,f'=SUMIFS(Income!$D$2:$D${N+1},Income!$F$2:$F${N+1},{i+1})')
    d.cell(r,3,f'=SUMIFS(Expenses!$D$2:$D${N+1},Expenses!$F$2:$F${N+1},{i+1})')
    d.cell(r,4,f'=B{r}-C{r}');d.cell(r,5,f'=D{r}' if i==0 else f'=E{r-1}+D{r}')
    for c in range(2,6): d.cell(r,c).number_format='#,##0.00'
d['A16']='Year total';d['A16'].font=Font(bold=True)
for c,L in zip(range(2,5),'BCD'): d.cell(16,c,f'=SUM({L}4:{L}15)');d.cell(16,c).number_format='#,##0.00'
d['A17']='Expense ratio';d['B17']='=IF(B16=0,0,C16/B16)';d['B17'].number_format='0.0%'
d.column_dimensions['A'].width=16
for L in 'BCDE': d.column_dimensions[L].width=14
p=wb.create_sheet('By Property')
p['A1']='Income, Expenses and Net per Property';p['A1'].font=Font(bold=True,size=16)
hdr(p,3,['Property','Income','Expenses','Net'])
for i in range(10):
    r=4+i;p.cell(r,1,f'=IF(Setup!A{5+i}="","",Setup!A{5+i})')
    p.cell(r,2,f'=IF(A{r}="","",SUMIFS(Income!$D$2:$D${N+1},Income!$B$2:$B${N+1},A{r}))')
    p.cell(r,3,f'=IF(A{r}="","",SUMIFS(Expenses!$D$2:$D${N+1},Expenses!$B$2:$B${N+1},A{r}))')
    p.cell(r,4,f'=IF(A{r}="","",B{r}-C{r})')
    for c in range(2,5): p.cell(r,c).number_format='#,##0.00'
hdr(p,16,['Expense category','Total','Share'])
for i in range(10):
    r=17+i;p.cell(r,1,f'=Setup!C{5+i}')
    p.cell(r,2,f'=SUMIFS(Expenses!$D$2:$D${N+1},Expenses!$C$2:$C${N+1},A{r})');p.cell(r,2).number_format='#,##0.00'
    p.cell(r,3,f'=IF(SUM($B$17:$B$26)=0,0,B{r}/SUM($B$17:$B$26))');p.cell(r,3).number_format='0.0%'
p.column_dimensions['A'].width=24
for L in 'BCD': p.column_dimensions[L].width=14
wb.save('rook-rental-income-expense-tracker.xlsx')
