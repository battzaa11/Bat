import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
wb=openpyxl.Workbook()
H=PatternFill('solid',fgColor='1F3A5F');HF=Font(bold=True,color='FFFFFF');INP=PatternFill('solid',fgColor='FFF8DC')
def hdr(ws,row,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v);c.fill=H;c.font=HF;c.alignment=Alignment(horizontal='center',wrap_text=True)
s=wb.active;s.title='Setup'
s['A1']='Maintenance Log - Setup';s['A1'].font=Font(bold=True,size=16)
s['A2']='Yellow cells are yours. List your units/properties and your vendors. Record-keeping template only; not financial, legal or tax advice.'
hdr(s,4,['Unit / property','Tenant','Notes'])
for r in range(5,25):
    for c in range(1,4): s.cell(r,c).fill=INP
s['A5']='Unit 1';s['B5']='Example Tenant'
hdr(s,4,['Unit / property','Tenant','Notes']);
s['E4']='Status list';s['E4'].font=Font(bold=True)
for i,v in enumerate(['Open','In progress','Waiting on parts','Done'],5): s.cell(i,5,v)
s['G4']='Priority list';s['G4'].font=Font(bold=True)
for i,v in enumerate(['Urgent','Normal','Low'],5): s.cell(i,7,v)
s['I4']='Category list';s['I4'].font=Font(bold=True)
for i,v in enumerate(['Plumbing','Electrical','Heating/AC','Appliance','Structure','Pest','Cleaning','Other'],5): s.cell(i,9,v)
for col,w in zip('ABCEGI',[18,22,30,18,12,16]): s.column_dimensions[col].width=w
g=wb.create_sheet('Log')
cols=['Ticket #','Date reported','Unit','Tenant (auto)','Category','Description','Priority','Status','Vendor','Date done','Cost (parts+labour)','Days open (auto)','Flag (auto)']
hdr(g,1,cols)
N=300
for r in range(2,N+2):
    g.cell(r,1,f'=IF(B{r}="","","T"&TEXT(ROW()-1,"000"))')
    g.cell(r,4,f'=IF(C{r}="","",IFERROR(INDEX(Setup!$B$5:$B$24,MATCH(C{r},Setup!$A$5:$A$24,0)),""))')
    g.cell(r,12,f'=IF(B{r}="","",IF(J{r}<>"",J{r}-B{r},TODAY()-B{r}))')
    g.cell(r,13,f'=IF(B{r}="","",IF(H{r}="Done","ok",IF(AND(G{r}="Urgent",L{r}>=2),"OVERDUE URGENT",IF(L{r}>=14,"STALE 14d+",IF(L{r}>=7,"7d+ open","")))))')
    g.cell(r,2).number_format='yyyy-mm-dd';g.cell(r,10).number_format='yyyy-mm-dd';g.cell(r,11).number_format='#,##0.00'
    g.cell(r,12).number_format='0'
    for c in (2,3,5,6,7,8,9,10,11): g.cell(r,c).fill=INP
dv=lambda f,col:(lambda d:(g.add_data_validation(d),d.add(f'{col}2:{col}{N+1}')))(DataValidation(type='list',formula1=f,allow_blank=True))
dv('=Setup!$A$5:$A$24','C');dv('=Setup!$I$5:$I$12','E');dv('=Setup!$G$5:$G$7','G');dv('=Setup!$E$5:$E$8','H')
red=PatternFill('solid',bgColor='F8CBAD');yel=PatternFill('solid',bgColor='FFEB9C')
g.conditional_formatting.add(f'A2:M{N+1}',FormulaRule(formula=['$M2="OVERDUE URGENT"'],fill=red))
g.conditional_formatting.add(f'A2:M{N+1}',FormulaRule(formula=['OR($M2="STALE 14d+",$M2="7d+ open")'],fill=yel))
for col,w in zip('ABCDEFGHIJKLM',[9,13,14,18,14,34,10,16,18,13,14,11,18]): g.column_dimensions[col].width=w
g.freeze_panes='A2'
d=wb.create_sheet('Summary')
d['A1']='Maintenance Summary';d['A1'].font=Font(bold=True,size=16)
rows=[('Tickets logged',f'=COUNT(Log!B2:B{N+1})'),('Open (not Done)',f'=COUNTIFS(Log!B2:B{N+1},"<>",Log!H2:H{N+1},"<>Done")'),
('Done',f'=COUNTIF(Log!H2:H{N+1},"Done")'),('Overdue urgent',f'=COUNTIF(Log!M2:M{N+1},"OVERDUE URGENT")'),
('Stale (14d+ open)',f'=COUNTIF(Log!M2:M{N+1},"STALE 14d+")'),('Total spend',f'=SUM(Log!K2:K{N+1})'),
('Average days to close',f'=IFERROR(AVERAGEIFS(Log!L2:L{N+1},Log!H2:H{N+1},"Done"),0)')]
for i,(a,b) in enumerate(rows,3): d.cell(i,1,a);d.cell(i,2,b)
d['B8'].number_format='#,##0.00';d['B9'].number_format='0.0'
hdr(d,12,['Unit','Tickets','Open','Spend'])
for i in range(20):
    r=13+i;d.cell(r,1,f'=IF(Setup!A{5+i}="","",Setup!A{5+i})')
    d.cell(r,2,f'=IF(A{r}="","",COUNTIF(Log!C$2:C${N+1},A{r}))')
    d.cell(r,3,f'=IF(A{r}="","",COUNTIFS(Log!C$2:C${N+1},A{r},Log!H$2:H${N+1},"<>Done"))')
    d.cell(r,4,f'=IF(A{r}="","",SUMIFS(Log!K$2:K${N+1},Log!C$2:C${N+1},A{r}))');d.cell(r,4).number_format='#,##0.00'
hdr(d,35,['Category','Tickets','Spend'])
for i in range(8):
    r=36+i;d.cell(r,1,f'=Setup!I{5+i}');d.cell(r,2,f'=COUNTIF(Log!E$2:E${N+1},A{r})');d.cell(r,3,f'=SUMIFS(Log!K$2:K${N+1},Log!E$2:E${N+1},A{r})');d.cell(r,3).number_format='#,##0.00'
d.column_dimensions['A'].width=26
# sample rows
import datetime as dt
t=dt.date.today()
for i,(dd,desc,pri,st) in enumerate([(t-dt.timedelta(20),'Dripping kitchen tap','Normal','Open'),(t-dt.timedelta(4),'No heating','Urgent','In progress'),(t-dt.timedelta(10),'Smoke alarm battery','Normal','Done')],2):
    g.cell(i,2,dd);g.cell(i,3,'Unit 1');g.cell(i,5,'Plumbing');g.cell(i,6,desc);g.cell(i,7,pri);g.cell(i,8,st)
g['J4']=t-dt.timedelta(8);g['K4']=15
c=wb.create_sheet('Tenant Request Form')
lines=['Maintenance Request - print or copy for tenants','','Unit:  ____________   Date: ____________','Name:  ____________   Phone/email: ____________','Describe the problem: ______________________________________','Where in the unit: ____________   When did it start: ____________','Is there water leaking, no heat, no power, or a safety risk?  Yes / No','Best times to enter: ____________   Pets in unit: ____________','','Enter the request in the Log sheet. Record-keeping template only.']
for i,l in enumerate(lines,1): c.cell(i,1,l)
c['A1'].font=Font(bold=True,size=14);c.column_dimensions['A'].width=90
wb.save('rook-maintenance-log.xlsx')
