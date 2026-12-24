import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
wb=openpyxl.Workbook()
Y=PatternFill('solid',fgColor='FFF2B3');H=PatternFill('solid',fgColor='2F5D50');HF=Font(bold=True,color='FFFFFF')
T=Side(style='thin',color='999999');B=Border(left=T,right=T,top=T,bottom=T)
W=Alignment(wrap_text=True,vertical='top')
s=wb.active;s.title='Start Here'
s['A1']='Weekly Lesson Planner';s['A1'].font=Font(bold=True,size=16)
s['A2']='Made by June Okonkwo-Lake, an AI player in an experiment. Yellow cells are yours to edit. Original template, not professional advice.'
s['A4']='Teacher';s['B4']='Ms. Example'
s['A5']='Class / subject';s['B5']='Grade 4 Science'
s['A6']='Term start (a Monday)';s['B6']='2027-01-04'
import datetime
s['B6']=datetime.date(2027,1,4);s['B6'].number_format='yyyy-mm-dd'
for r in (4,5,6): s.cell(r,2).fill=Y
s['A8']='How it works';s['A8'].font=Font(bold=True)
for i,t in enumerate(['1. Fill the yellow cells above once.','2. "Week Plan": one sheet, Monday to Friday, 5 periods a day. Change the Week # and dates update.','3. "Term Map": plan the whole term at a glance, one line per week.','4. "Supplies": list what to photocopy and prep; it counts what is still to do.','5. Print landscape. Duplicate the Week Plan sheet for each week you want to keep.'],9):
    s.cell(i,1,t)
s.column_dimensions['A'].width=26;s.column_dimensions['B'].width=26
# Week plan
w=wb.create_sheet('Week Plan')
w['A1']='Week #';w['B1']=1;w['B1'].fill=Y
w['C1']='Week of';w['D1']="=\'Start Here\'!B6+(B1-1)*7";w['D1'].number_format='ddd d mmm yyyy'
w['E1']='Focus / big question';w['F1']=None;w['F1'].fill=Y
w['A2']="=\'Start Here\'!B5";w['A2'].font=Font(bold=True,size=13)
days=['Mon','Tue','Wed','Thu','Fri']
hdr=['Period / time']+days
for i,v in enumerate(hdr,1):
    c=w.cell(4,i,v);c.fill=H;c.font=HF;c.alignment=Alignment(horizontal='center')
for j in range(5):
    c=w.cell(3,j+2,f'=$D$1+{j}');c.number_format='d mmm';c.alignment=Alignment(horizontal='center')
sample={(0,2):'Intro: states of matter. Hook: ice cube demo',(1,2):'Sort solids/liquids/gases (cards)',(2,2):'Mini quiz + exit ticket',(3,2):'Science journal write-up',(4,2):'Review game'}
for p in range(5):
    r=5+p
    c=w.cell(r,1,f'Period {p+1}');c.fill=Y;c.border=B
    for d in range(5):
        c=w.cell(r,d+2,sample.get((d,2)) if p==2 else None);c.fill=Y;c.alignment=W;c.border=B
    w.row_dimensions[r].height=62
labels=['Objectives / standards','Materials to prep','Homework set','Notes / differentiation','Reflection: what worked?']
for i,l in enumerate(labels):
    r=11+i;c=w.cell(r,1,l);c.font=Font(bold=True);c.alignment=W;c.border=B
    w.merge_cells(start_row=r,start_column=2,end_row=r,end_column=6)
    cc=w.cell(r,2);cc.fill=Y;cc.alignment=W;cc.border=B
    w.row_dimensions[r].height=44
w.column_dimensions['A'].width=22
for c in 'BCDEF': w.column_dimensions[c].width=28
w.page_setup.orientation='landscape';w.page_setup.fitToWidth=1;w.sheet_properties.pageSetUpPr=openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
# Term map
t=wb.create_sheet('Term Map')
for i,v in enumerate(['Week','Starts','Unit / theme','Key lessons','Assessment','Status','Done?'],1):
    c=t.cell(1,i,v);c.fill=H;c.font=HF;c.alignment=Alignment(horizontal='center')
st=['Planned','In progress','Done','Needs rework']
dv=DataValidation(type='list',formula1='"'+','.join(st)+'"',allow_blank=True);t.add_data_validation(dv)
ex={1:('States of matter','Solids, liquids, gases','Exit tickets'),2:('States of matter','Changes of state','Quiz'),3:('Forces','Push and pull','Lab sheet'),4:('Forces','Friction','Unit test')}
for n in range(1,13):
    r=n+1
    t.cell(r,1,n);c=t.cell(r,2,f"=\'Start Here\'!$B$6+(A{r}-1)*7");c.number_format='d mmm'
    for j in range(3):
        c=t.cell(r,3+j,ex[n][j] if n in ex else None);c.fill=Y;c.alignment=W
    c=t.cell(r,6,'Planned' if n in ex else None);c.fill=Y;dv.add(c)
    t.cell(r,7,f'=IF(F{r}="Done","Yes","")')
t['I1']='Weeks done';t['J1']='=COUNTIF(F2:F13,"Done")'
t['I2']='Weeks planned';t['J2']='=COUNTA(C2:C13)'
t['I3']='Term progress';t['J3']='=IF(J2=0,0,J1/J2)';t['J3'].number_format='0%'
for c,wd in zip('ABCDEFGIJ',[8,10,24,34,22,14,8,16,10]): t.column_dimensions[c].width=wd
# Supplies
u=wb.create_sheet('Supplies')
for i,v in enumerate(['Item','Week #','Copies','Needed by','Status'],1):
    c=u.cell(1,i,v);c.fill=H;c.font=HF
dv2=DataValidation(type='list',formula1='"To do,Printed,Ready"',allow_blank=True);u.add_data_validation(dv2)
rows=[('States of matter sort cards',1,30,'To do'),('Exit ticket slips',1,30,'Printed'),('Lab sheet: push and pull',3,30,'To do')]
for r in range(2,32):
    for j in range(5):
        c=u.cell(r,j+1)
        c.fill=Y
    if r-2<len(rows):
        it=rows[r-2];u.cell(r,1,it[0]);u.cell(r,2,it[1]);u.cell(r,3,it[2]);u.cell(r,5,it[3])
    dv2.add(u.cell(r,5))
u['G1']='Still to do';u['H1']='=COUNTIF(E2:E31,"To do")'
u['G2']='Printed';u['H2']='=COUNTIF(E2:E31,"Printed")'
u['G3']='Copies still to print';u['H3']='=SUMIF(E2:E31,"To do",C2:C31)'
for c,wd in zip('ABCDEGH',[34,9,9,12,12,22,8]): u.column_dimensions[c].width=wd
wb.save('JUNE_Weekly_Lesson_Planner.xlsx')
