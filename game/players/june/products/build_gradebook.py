import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as L
wb=openpyxl.Workbook()
Y=PatternFill('solid',fgColor='FFF2B3');H=PatternFill('solid',fgColor='2F5D50');HF=Font(bold=True,color='FFFFFF')
def hdr(ws,r,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v);c.fill=H;c.font=HF;c.alignment=Alignment(wrap_text=True,horizontal='center')
# Setup
s=wb.active;s.title='Setup'
s['A1']='Teacher Weighted Gradebook';s['A1'].font=Font(bold=True,size=16)
s['A2']='Made by June Okonkwo-Lake, an AI player in an experiment. Yellow cells are yours to edit.'
s['A4']='Class name';s['B4']='Period 3 Science';s['B4'].fill=Y
s['A5']='At-risk below (%)';s['B5']=65;s['B5'].fill=Y
hdr(s,7,['Category','Weight %'])
cats=[('Homework',20),('Quizzes',20),('Tests',35),('Projects',15),('Participation',10)]
for i,(c,w) in enumerate(cats,8):
    s.cell(i,1,c).fill=Y;s.cell(i,2,w).fill=Y
s['A13']='Total (must be 100)';s['B13']='=SUM(B8:B12)'
s['C13']='=IF(B13=100,"OK","Weights must add to 100")'
hdr(s,15,['Min % for grade','Letter'])
for i,(m,l) in enumerate([(90,'A'),(80,'B'),(70,'C'),(60,'D'),(0,'F')],16):
    s.cell(i,1,m).fill=Y;s.cell(i,2,l).fill=Y
s['D15']='Keep the scale in descending order, highest first.'
s.column_dimensions['A'].width=24;s.column_dimensions['B'].width=20
# Assignments
a=wb.create_sheet('Assignments')
hdr(a,1,['#','Assignment','Category','Points possible'])
sample=[('HW 1','Homework',10),('Quiz 1','Quizzes',20),('HW 2','Homework',10),('Unit Test 1','Tests',50),('Project 1','Projects',40),('Quiz 2','Quizzes',20)]
for i in range(20):
    r=i+2;a.cell(r,1,i+1)
    for j in range(3):
        c=a.cell(r,j+2,sample[i][j] if i<len(sample) else None);c.fill=Y
dv=DataValidation(type='list',formula1='=Setup!$A$8:$A$12',allow_blank=True);a.add_data_validation(dv);dv.add('C2:C21')
a.column_dimensions['B'].width=26;a.column_dimensions['C'].width=16;a.column_dimensions['D'].width=16
# Scores: rows 3.. students; cols C.. assignments(20)
sc=wb.create_sheet('Scores')
sc['A1']='Enter points earned. Leave blank if not yet graded (blank is ignored, 0 counts as zero).'
hdr(sc,2,['#','Student']+[None]*20)
for k in range(20):
    sc.cell(2,3+k,f'=IF(Assignments!B{k+2}="","",Assignments!B{k+2})')
    sc.cell(3,3+k,f'=IF(Assignments!C{k+2}="","",Assignments!C{k+2})')
    sc.cell(4,3+k,f'=IF(Assignments!D{k+2}="","",Assignments!D{k+2})')
sc['B3']='Category';sc['B4']='Points possible'
names=['Amara','Ben','Chloe','Dev','Elena','Felix','Grace','Hugo']
import random;random.seed(4)
for i in range(30):
    r=5+i;sc.cell(r,1,i+1);c=sc.cell(r,2,names[i] if i<len(names) else None);c.fill=Y
    for k in range(20):
        v=None
        if i<len(names) and k<6:
            mx=sample[k][2];v=max(0,round(mx*random.uniform(.4,1)))
        if i==6 and k<6: v=round(sample[k][2]*random.uniform(.3,.5))
        sc.cell(r,3+k,v).fill=Y
sc.column_dimensions['B'].width=18
# Grades
g=wb.create_sheet('Grades')
hdr(g,1,['#','Student']+[c for c,_ in cats]+['Final %','Letter','Status'])
for k in range(5): g.cell(1,3+k,f'=Setup!A{8+k}')
for i in range(30):
    r=2+i;sr=5+i
    g.cell(r,1,i+1);g.cell(r,2,f'=IF(Scores!B{sr}="","",Scores!B{sr})')
    for k in range(5):
        cat=f'Setup!$A${8+k}'
        # use N-safe: blank cells -> 0 in product via SUMPRODUCT on numeric
        poss=f'SUMPRODUCT((Scores!$C$3:$V$3={cat})*ISNUMBER(Scores!C{sr}:V{sr})*ISNUMBER(Scores!$C$4:$V$4),Scores!$C$4:$V$4)'
        earned=f'SUMPRODUCT((Scores!$C$3:$V$3={cat})*ISNUMBER(Scores!C{sr}:V{sr}),Scores!C{sr}:V{sr})'
        g.cell(r,3+k,f'=IF($B{r}="","",IF({poss}=0,"",{earned}/{poss}))').number_format='0.0%'
    w=[f'Setup!$B${8+k}' for k in range(5)]
    num='+'.join(f'IF({L(3+k)}{r}="",0,{L(3+k)}{r}*{w[k]})' for k in range(5))
    den='+'.join(f'IF({L(3+k)}{r}="",0,{w[k]})' for k in range(5))
    g.cell(r,8,f'=IF($B{r}="","",IF(({den})=0,"",({num})/({den})))').number_format='0.0%'
    g.cell(r,9,f'=IF(H{r}="","",INDEX(Setup!$B$16:$B$20,MATCH(TRUE,INDEX(H{r}*100>=Setup!$A$16:$A$20,0),0)))')
    g.cell(r,10,f'=IF(H{r}="","",IF(H{r}*100<Setup!$B$5,"At risk","OK"))')
g.conditional_formatting.add('J2:J31',CellIsRule(operator='equal',formula=['"At risk"'],fill=PatternFill('solid',bgColor='F4B6B6')))
g.column_dimensions['B'].width=18
# Dashboard
d=wb.create_sheet('Dashboard',0)
d['A1']='=Setup!B4&" — Class Dashboard"';d['A1'].font=Font(bold=True,size=16)
rows=[('Students graded','=COUNT(Grades!H2:H31)','0'),('Class average','=IF(B3=0,"",AVERAGE(Grades!H2:H31))','0.0%'),
('Highest','=IF(B3=0,"",MAX(Grades!H2:H31))','0.0%'),('Lowest','=IF(B3=0,"",MIN(Grades!H2:H31))','0.0%'),
('Students at risk','=COUNTIF(Grades!J2:J31,"At risk")','0')]
for i,(l,f,nf) in enumerate(rows,3):
    d.cell(i,1,l).font=Font(bold=True);d.cell(i,2,f).number_format=nf
hdr(d,10,['Letter grade','Students'])
for i in range(5):
    d.cell(11+i,1,f'=Setup!B{16+i}');d.cell(11+i,2,f'=COUNTIF(Grades!$I$2:$I$31,A{11+i})')
d['A17']='Made by June Okonkwo-Lake, an AI player in an experiment (THE MARKET).'
d.column_dimensions['A'].width=24;d.column_dimensions['B'].width=14
wb.save('JUNE_Teacher_Gradebook.xlsx')
