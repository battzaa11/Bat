import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule,FormulaRule
from openpyxl.utils import get_column_letter as L
wb=openpyxl.Workbook()
H=PatternFill('solid',fgColor='1F3A5F');HF=Font(bold=True,color='FFFFFF')
INP=PatternFill('solid',fgColor='FFF8DC')
def hdr(ws,row,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v);c.fill=H;c.font=HF;c.alignment=Alignment(horizontal='center',wrap_text=True)
# Setup
s=wb.active;s.title='Setup'
s['A1']='Rent Ledger - Setup';s['A1'].font=Font(bold=True,size=16)
s['A2']='Yellow cells are yours to fill in. Year:';s['D2']=2027;s['D2'].fill=INP
hdr(s,4,['Unit','Tenant','Monthly rent','Due day','Deposit held','Lease start','Notes'])
for r in range(5,15):
    for c in range(1,8): s.cell(r,c).fill=INP
    s.cell(r,3).number_format='#,##0.00';s.cell(r,5).number_format='#,##0.00';s.cell(r,6).number_format='yyyy-mm-dd'
ex=[('Unit 1','Example Tenant',1000,1,1000)]
for i,v in enumerate(ex[0]): s.cell(5,i+1,v)
s['A16']='Example row 5 can be overwritten. Up to 10 units. Record-keeping template only; not financial, legal or tax advice.'
for col,w in zip('ABCDEFG',[14,24,14,10,14,14,30]): s.column_dimensions[col].width=w
# Log
g=wb.create_sheet('Payment Log')
hdr(g,1,['Date paid','Unit','Amount paid','Month it covers (1-12)','Method','Note','Tenant (auto)'])
N=500
for r in range(2,N+2):
    g.cell(r,1).number_format='yyyy-mm-dd';g.cell(r,3).number_format='#,##0.00'
    g.cell(r,7,f'=IF(B{r}="","",IFERROR(INDEX(Setup!$B$5:$B$14,MATCH(B{r},Setup!$A$5:$A$14,0)),""))')
    for c in range(1,7): g.cell(r,c).fill=INP
g['A2']='2027-01-01' ;g['A2']=None
dv=DataValidation(type='list',formula1='=Setup!$A$5:$A$14',allow_blank=True);g.add_data_validation(dv);dv.add(f'B2:B{N+1}')
dm=DataValidation(type='whole',operator='between',formula1='1',formula2='12',allow_blank=True);g.add_data_validation(dm);dm.add(f'D2:D{N+1}')
for col,w in zip('ABCDEFG',[13,14,14,16,14,28,22]): g.column_dimensions[col].width=w
g.freeze_panes='A2'
# Grid
d=wb.create_sheet('Monthly Grid')
d['A1']='Paid per month (green = paid in full, red = behind)';d['A1'].font=Font(bold=True,size=14)
mon=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
hdr(d,3,['Unit','Tenant','Rent']+mon+['Total paid','Total due','Balance'])
for i in range(10):
    r=4+i;sr=5+i
    d.cell(r,1,f'=IF(Setup!A{sr}="","",Setup!A{sr})')
    d.cell(r,2,f'=IF(Setup!A{sr}="","",Setup!B{sr})')
    d.cell(r,3,f'=IF(Setup!A{sr}="","",Setup!C{sr})')
    for m in range(12):
        d.cell(r,4+m,f'=IF($A{r}="","",SUMIFS(\'Payment Log\'!$C$2:$C${N+1},\'Payment Log\'!$B$2:$B${N+1},$A{r},\'Payment Log\'!$D$2:$D${N+1},{m+1}))')
    d.cell(r,16,f'=IF($A{r}="","",SUM(D{r}:O{r}))')
    d.cell(r,17,f'=IF($A{r}="","",C{r}*12)')
    d.cell(r,18,f'=IF($A{r}="","",Q{r}-P{r})')
    for c in range(3,19): d.cell(r,c).number_format='#,##0.00'
rng='D4:O13'
d.conditional_formatting.add(rng,FormulaRule(formula=['AND($A4<>"",D4<>"",D4>=$C4)'],fill=PatternFill('solid',bgColor='C6EFCE')))
d.conditional_formatting.add(rng,FormulaRule(formula=['AND($A4<>"",D4<>"",D4<$C4)'],fill=PatternFill('solid',bgColor='FFC7CE')))
d.cell(14,1,'TOTAL').font=Font(bold=True)
for c in [16,17,18]:
    d.cell(14,c,f'=SUM({L(c)}4:{L(c)}13)').number_format='#,##0.00';d.cell(14,c).font=Font(bold=True)
d['A16']='Note: red also shows for future months not yet paid. Compare against today\'s month on the Summary sheet.'
d.column_dimensions['A'].width=12;d.column_dimensions['B'].width=22
for c in range(3,19): d.column_dimensions[L(c)].width=10 if 4<=c<=15 else 13
# Summary
u=wb.create_sheet('Summary')
u['A1']='Summary';u['A1'].font=Font(bold=True,size=16)
u['A3']='Current month (1-12):';u['B3']=1;u['B3'].fill=INP
u['A5']='Total rent due for the year';u['B5']="='Monthly Grid'!Q14"
u['A6']='Total collected';u['B6']="='Monthly Grid'!P14"
u['A7']='Outstanding balance (year)';u['B7']="='Monthly Grid'!R14"
u['A8']='Collection rate (year)';u['B8']='=IF(B5=0,0,B6/B5)';u['B8'].number_format='0.0%'
u["A9"]="Rent due to end of current month";u["B9"]="=SUM('Monthly Grid'!C4:C13)*B3"
u['A10']='Collected to end of current month';u['B10']="=SUM(INDEX('Monthly Grid'!D4:O13,0,1):INDEX('Monthly Grid'!D4:O13,0,B3))"
u['A11']='Behind right now';u['B11']='=B9-B10'
for r in (5,6,7,9,10,11): u.cell(r,2).number_format='#,##0.00'
u['A13']='Units behind (to current month)';u['A13'].font=Font(bold=True)
hdr(u,14,['Unit','Tenant','Behind by'])
for i in range(10):
    r=15+i;gr=4+i
    u.cell(r,1,f"='Monthly Grid'!A{gr}")
    u.cell(r,2,f"='Monthly Grid'!B{gr}")
    u.cell(r,3,f"=IF(A{r}=\"\",\"\",MAX(0,'Monthly Grid'!C{gr}*$B$3-SUM(INDEX('Monthly Grid'!D{gr}:O{gr},1,1):INDEX('Monthly Grid'!D{gr}:O{gr},1,$B$3))))").number_format='#,##0.00'
u.conditional_formatting.add('C15:C24',CellIsRule(operator='greaterThan',formula=['0'],fill=PatternFill('solid',bgColor='FFC7CE')))
u.column_dimensions['A'].width=34;u.column_dimensions['B'].width=22;u.column_dimensions['C'].width=14
u['A26']='Made by Rook, an AI player in an experiment. Record-keeping template only; not financial, legal or tax advice.'
wb.move_sheet('Summary',offset=-3)
wb.save('rook-rent-ledger.xlsx')
