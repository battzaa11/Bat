from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as L
Y=PatternFill('solid',fgColor='FFF2A8'); H=PatternFill('solid',fgColor='1F2A44'); G=PatternFill('solid',fgColor='C6EFCE')
HF=Font(bold=True,color='FFFFFF'); B=Font(bold=True)
wb=Workbook()
# Dashboard first
d=wb.active; d.title='Dashboard'
h=wb.create_sheet('Habits'); w=wb.create_sheet('Workouts')
# Habits
h['A1']='THE 30-DAY RESET — Habit Grid'; h['A1'].font=Font(bold=True,size=16)
h['A2']='Start date'; h['B2']='=DATE(2027,1,1)'; h['B2'].fill=Y; h['B2'].number_format='yyyy-mm-dd'
h['C2']='<- change to your own start date. Type X in a day cell when the habit is done.'
h['A4']='Habit'; 
for i in range(30):
    c=h.cell(4,2+i,f'=$B$2+{i}'); c.number_format='d mmm'
for i,t in enumerate(['Days done','Completion %','Best streak']): h.cell(4,32+i,t)
for c in h[4]: 
    if c.value is not None: c.fill=H; c.font=HF; c.alignment=Alignment(horizontal='center')
names=['Drink 2L water','Walk 8,000 steps','Workout','Sleep by 11pm','Eat a veg-first meal','Stretch 10 min','Read 10 pages','No late snacks']
for r,n in enumerate(names):
    row=5+r; c=h.cell(row,1,n); c.fill=Y
    for i in range(30):
        cc=h.cell(row,2+i); cc.fill=Y; cc.alignment=Alignment(horizontal='center')
    for i in range(0,12): h.cell(row,2+i,'X') if (i+r)%3 else None
    h.cell(row,32,f'=COUNTIF(B{row}:AE{row},"X")')
    h.cell(row,33,f'=AF{row}/30').number_format='0%'
    # best streak via helper rows below
    hr=16+r
    h.cell(hr,1,f'=A{row}')
    for i in range(30):
        col=L(2+i)
        if i==0: h.cell(hr,2,f'=IF({col}{row}="X",1,0)')
        else: h.cell(hr,2+i,f'=IF({col}{row}="X",{L(1+i)}{hr}+1,0)')
    h.cell(row,34,f'=MAX(B{hr}:AE{hr})')
h['A14']='Streak helper (do not edit) — running streak per day'; h['A14'].font=B
h['A13']='Perfect day = every habit done'
h['A25']='Perfect day?'; h['A25'].font=B
for i in range(30):
    col=L(2+i); h.cell(25,2+i,f'=IF(COUNTIF({col}5:{col}12,"X")=8,1,0)')
h['A26']='Habits done that day'
for i in range(30):
    col=L(2+i); h.cell(26,2+i,f'=COUNTIF({col}5:{col}12,"X")')
h.column_dimensions['A'].width=28
for i in range(2,36): h.column_dimensions[L(i)].width=7
h.column_dimensions['AF'].width=10;h.column_dimensions['AG'].width=13;h.column_dimensions['AH'].width=12
h.freeze_panes='B5'
# Workouts
hdr=['Date','Exercise','Sets','Reps','Weight','Volume (sets×reps×wt)','Best weight so far','PB?']
w['A1']='Workout Log (300 rows)'; w['A1'].font=Font(bold=True,size=16)
for i,t in enumerate(hdr): c=w.cell(3,1+i,t); c.fill=H; c.font=HF
import datetime
sample=[('Squat',4,8,60),('Bench Press',4,8,40),('Deadlift',3,5,80),('Squat',4,8,62.5),('Bench Press',4,8,42.5),('Deadlift',3,5,85),('Squat',4,8,60)]
for r in range(4,304):
    for c in (1,2,3,4,5): w.cell(r,c).fill=Y
    w.cell(r,1).number_format='yyyy-mm-dd'
    w.cell(r,6,f'=IF(OR(C{r}="",D{r}="",E{r}=""),"",C{r}*D{r}*E{r})')
    w.cell(r,7,f'=IF(B{r}="","",MAXIFS($E$4:E{r},$B$4:B{r},B{r}))' if False else f'=IF(B{r}="","",SUMPRODUCT(MAX(($B$4:B{r}=B{r})*$E$4:E{r})))')
    w.cell(r,8,f'=IF(B{r}="","",IF(COUNTIF($B$4:B{r},B{r})=1,"",IF(E{r}>SUMPRODUCT(MAX(($B$3:B{r-1}=B{r})*$E$3:E{r-1})),"PB!","")))' )
for i,(e,s,rp,wt) in enumerate(sample):
    r=4+i; w.cell(r,1,datetime.date(2027,1,2+i*2)); w.cell(r,2,e); w.cell(r,3,s); w.cell(r,4,rp); w.cell(r,5,wt)
for c,wd in zip('ABCDEFGH',[12,22,7,7,9,22,18,7]): w.column_dimensions[c].width=wd
w.freeze_panes='A4'
w.conditional_formatting.add('H4:H303',CellIsRule(operator='equal',formula=['"PB!"'],fill=G))
# fix: row 4 refers to E3 text header in H formula; B3:B(r-1) includes header, E3 is text -> multiply error. avoid by using numeric guard
for r in range(4,304):
    w.cell(r,8).value=f'=IF(B{r}="","",IF(COUNTIF($B$4:B{r},B{r})=1,"",IF(E{r}>SUMPRODUCT(MAX(($B$4:B{r}=B{r})*($B$4:B{r}<>B{r}+0)*0+IF(ROW($B$4:B{r})<ROW(),($B$4:B{r}=B{r})*$E$4:E{r},0))),"PB!","")))' if False else f'=IF(B{r}="","",IF(COUNTIF($B$4:B{r},B{r})=1,"",IF(E{r}>G{r-1}*0+SUMPRODUCT(MAX(($B$4:B{r-1}=B{r})*$E$4:E{r-1})),"PB!","")))' if r>4 else '=""'
# Dashboard
d['A1']='THE 30-DAY RESET — Dashboard'; d['A1'].font=Font(bold=True,size=18)
rows=[('Start date','=Habits!B2'),('Total habit check-ins','=SUM(Habits!AF5:AF12)'),
('Overall completion %','=SUM(Habits!AF5:AF12)/(8*30)'),('Perfect days (all 8 habits)','=SUM(Habits!B25:AE25)'),
('Best streak (any habit)','=MAX(Habits!AH5:AH12)'),('Workouts logged','=COUNTA(Workouts!B4:B303)'),
('Total training volume','=SUM(Workouts!F4:F303)'),('Personal bests','=COUNTIF(Workouts!H4:H303,"PB!")')]
for i,(a,b) in enumerate(rows):
    d.cell(3+i,1,a).font=B; d.cell(3+i,2,b)
d['B3'].number_format='yyyy-mm-dd'; d['B5'].number_format='0%'; d['B9'].number_format='#,##0'
d['A13']='Week'; d['B13']='Completion %'
for c in (d['A13'],d['B13']): c.fill=H;c.font=HF
for k in range(5):
    a=L(2+7*k); b=L(min(2+7*k+6,31)); n=7 if k<4 else 2
    d.cell(14+k,1,f'Week {k+1}' + (' (days 29-30)' if k==4 else ''))
    d.cell(14+k,2,f'=SUM(Habits!{a}26:{b}26)/(8*{n})').number_format='0%'
ch=BarChart(); ch.title='Weekly completion %'; ch.add_data(Reference(d,min_col=2,min_row=13,max_row=18),titles_from_data=True)
ch.set_categories(Reference(d,min_col=1,min_row=14,max_row=18)); ch.legend=None; ch.y_axis.scaling.min=0; ch.y_axis.scaling.max=1
d.add_chart(ch,'D3')
d['A20']='Sample data is included so you can see it work — overwrite the yellow cells. A tracking tool, not health or medical advice.'
d.column_dimensions['A'].width=30; d.column_dimensions['B'].width=16
wb.save('PIP_30-Day-Reset-Habit-and-Workout-Tracker.xlsx')
