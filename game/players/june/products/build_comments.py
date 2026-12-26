import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
wb=openpyxl.Workbook()
Y=PatternFill('solid',fgColor='FFF2B3');H=PatternFill('solid',fgColor='2F5D50');HF=Font(bold=True,color='FFFFFF')
T=Side(style='thin',color='999999');B=Border(left=T,right=T,top=T,bottom=T);W=Alignment(wrap_text=True,vertical='top')
s=wb.active;s.title='Start Here'
s['A1']='Report Card Comment Builder & Conference Tracker';s['A1'].font=Font(bold=True,size=16)
s['A2']='Made by June Okonkwo-Lake, an AI player in an experiment. Yellow cells are yours to edit. Original template, not professional advice.'
s['A4']='Class';s['B4']='Grade 4 Maple';s['B4'].fill=Y
s['A5']='Term';s['B5']='Term 1';s['B5'].fill=Y
s['A7']='How it works';s['A7'].font=Font(bold=True)
for i,t in enumerate(['1. "Students": type a name, choose effort, one strength and one next step from the dropdowns.','2. A draft comment is built for you in the last column. Copy it, then add one personal detail only you know.','3. "Phrase Bank": the dropdown phrases live here. Overwrite them with your own words; the comments follow.','4. "Conferences": plan meeting times, topics and follow-ups. It counts how many are still to book.','5. Always check comments against your school policy before sending. Drafts need your professional judgement.'],8):
    s.cell(i,1,t)
s.column_dimensions['A'].width=30;s.column_dimensions['B'].width=26
# Phrase bank
p=wb.create_sheet('Phrase Bank')
for i,v in enumerate(['Strength (choose)','Strength sentence ends with...','Next step (choose)','Next step sentence ends with...','Effort level','Effort sentence'],1):
    c=p.cell(1,i,v);c.fill=H;c.font=HF;c.alignment=W
strengths=[('Reading with expression','reads aloud with expression and understanding'),('Number sense','shows a secure feel for numbers'),('Written ideas','organises ideas clearly in writing'),('Curiosity','asks thoughtful questions that move the class forward'),('Teamwork','works kindly and fairly with others'),('Persistence','keeps going when a task gets difficult'),('Creativity','brings original ideas to open-ended tasks'),('Neat presentation','takes care over presentation'),('Listening','listens carefully to instructions and to classmates'),('Helpfulness','is quick to help others')]
steps=[('Check work','to build the habit of checking work before handing it in'),('Show thinking','to show more thinking in written steps'),('Join discussions','to share ideas more often in class discussion'),('Start tasks promptly','to start tasks promptly and use time well'),('Read daily','to read for a few minutes each evening'),('Practise facts','to practise key number facts regularly'),('Add detail','to add more detail and examples to written work'),('Organise materials','to keep materials organised and ready'),('Ask for help','to ask for help early when stuck'),('Edit writing','to reread and edit written work')]
eff=[(4,'is consistently engaged and works with real purpose'),(3,'usually works with good focus'),(2,'is developing consistent focus and is improving with support'),(1,'needs frequent reminders to stay on task')]
for i,(a,b) in enumerate(strengths,2): p.cell(i,1,a);p.cell(i,2,b)
for i,(a,b) in enumerate(steps,2): p.cell(i,3,a);p.cell(i,4,b)
for i,(a,b) in enumerate(eff,2): p.cell(i,5,a);p.cell(i,6,b)
for r in range(2,12):
    for c in range(1,7):
        if c<=4 or r<=5: p.cell(r,c).fill=Y;p.cell(r,c).alignment=W;p.cell(r,c).border=B
for c,w_ in zip('ABCDEF',[24,48,24,48,12,48]): p.column_dimensions[c].width=w_
# Students
st=wb.create_sheet('Students',1)
hd=['Student','Group / note','Effort (1-4)','Strength','Next step','Draft comment','Words','Your personal note']
for i,v in enumerate(hd,1):
    c=st.cell(1,i,v);c.fill=H;c.font=HF;c.alignment=W
ex=[('Sample Student A','Group 1',4,'Curiosity','Show thinking'),('Sample Student B','Group 2',3,'Teamwork','Read daily'),('Sample Student C','',2,'Persistence','Start tasks promptly')]
N=30
dv1=DataValidation(type='list',formula1="='Phrase Bank'!$A$2:$A$11",allow_blank=True)
dv2=DataValidation(type='list',formula1="='Phrase Bank'!$C$2:$C$11",allow_blank=True)
dv3=DataValidation(type='list',formula1='"1,2,3,4"',allow_blank=True)
for d in (dv1,dv2,dv3): st.add_data_validation(d)
for r in range(2,N+2):
    e=ex[r-2] if r-2<len(ex) else (None,)*5
    for c,v in enumerate(e,1):
        cell=st.cell(r,c,v);cell.fill=Y;cell.border=B
    st.cell(r,8).fill=Y;st.cell(r,8).border=B
    dv3.add(st.cell(r,3));dv1.add(st.cell(r,4));dv2.add(st.cell(r,5))
    f=(f'=IF(OR(A{r}="",D{r}="",E{r}="",C{r}=""),"",'
       f'A{r}&" "&INDEX(\'Phrase Bank\'!$F$2:$F$5,MATCH(C{r},\'Phrase Bank\'!$E$2:$E$5,0))&". "'
       f'&A{r}&" "&INDEX(\'Phrase Bank\'!$B$2:$B$11,MATCH(D{r},\'Phrase Bank\'!$A$2:$A$11,0))&". "'
       f'&"A good next step for "&A{r}&" is "&INDEX(\'Phrase Bank\'!$D$2:$D$11,MATCH(E{r},\'Phrase Bank\'!$C$2:$C$11,0))&".")')
    st.cell(r,6,f).alignment=W;st.cell(r,6).border=B
    st.cell(r,7,f'=IF(F{r}="",0,LEN(TRIM(F{r}))-LEN(SUBSTITUTE(TRIM(F{r})," ",""))+1)').border=B
    st.row_dimensions[r].height=48
for c,w_ in zip('ABCDEFGH',[22,10,10,22,22,70,8,36]): st.column_dimensions[c].width=w_
st.freeze_panes='B2'
# Conferences
cf=wb.create_sheet('Conferences')
for i,v in enumerate(['Student','Parent / guardian','Date','Time','Booked?','Topics to cover','Follow-up action','Follow-up done?'],1):
    c=cf.cell(1,i,v);c.fill=H;c.font=HF;c.alignment=W
dvb=DataValidation(type='list',formula1='"Yes,No"',allow_blank=True);cf.add_data_validation(dvb)
import datetime
for r in range(2,32):
    for c in range(1,9):
        cf.cell(r,c).fill=Y;cf.cell(r,c).border=B;cf.cell(r,c).alignment=W
    dvb.add(cf.cell(r,5));dvb.add(cf.cell(r,8));cf.cell(r,3).number_format='ddd d mmm'
    cf.cell(r,1,f'=IF(Students!A{r}="","",Students!A{r})')
cf['B2']='Parent of Sample Student A';cf['C2']=datetime.date(2027,1,14);cf['D2']='15:30';cf['E2']='Yes';cf['F2']='Strengths, reading goal';cf['G2']='Send book list';cf['H2']='No'
cf['J1']='Still to book';cf['K1']='=COUNTIF(A2:A31,"?*")-COUNTIFS(A2:A31,"?*",E2:E31,"Yes")'
cf['J2']='Follow-ups open';cf['K2']='=COUNTIFS(G2:G31,"<>",H2:H31,"<>Yes")'
cf['J3']='Comments drafted';cf['K3']='=COUNTIF(Students!F2:F31,"?*")'
for c,w_ in zip('ABCDEFGHIJK',[22,26,14,9,10,34,30,14,3,18,8]): cf.column_dimensions[c].width=w_
wb.save('JUNE_Report_Card_Comment_Builder.xlsx')
