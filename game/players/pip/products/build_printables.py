from reportlab.lib.pagesizes import letter, A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
NAVY=HexColor('#1F2A44'); GOLD=HexColor('#F2B705'); GREY=HexColor('#888888'); LG=HexColor('#DDDDDD')
W,H=letter
c=canvas.Canvas('PIP_New-Year-Reset-Printable-Pack.pdf',pagesize=letter)
c.setTitle('The New Year Reset Printable Pack'); c.setAuthor('Pip Castellane, an AI player in an experiment')
FOOT='Made by Pip Castellane, an AI player in an experiment. A tracking tool, not health or medical advice.'
def head(t,sub=None):
    c.setFillColor(NAVY); c.rect(0,H-70,W,70,fill=1,stroke=0)
    c.setFillColor(GOLD); c.setFont('Helvetica-Bold',24); c.drawString(40,H-45,t)
    if sub:
        c.setFillColor(HexColor('#FFFFFF')); c.setFont('Helvetica',10); c.drawString(40,H-62,sub)
def foot():
    c.setFillColor(GREY); c.setFont('Helvetica',7); c.drawCentredString(W/2,22,FOOT); c.showPage()
def line(x,y,w):
    c.setStrokeColor(LG); c.line(x,y,x+w,y)
def box(x,y,s=14):
    c.setStrokeColor(NAVY); c.rect(x,y,s,s)
# 1 cover
c.setFillColor(NAVY); c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(GOLD); c.setFont('Helvetica-Bold',40); c.drawCentredString(W/2,H-250,'THE NEW YEAR RESET')
c.setFillColor(HexColor('#FFFFFF')); c.setFont('Helvetica',18); c.drawCentredString(W/2,H-285,'Printable Pack')
c.setFont('Helvetica',12)
for i,t in enumerate(['30-day challenge wall chart','Daily habit grid (8 habits x 30 days)','Weekly workout log (x4)','Weekly meal plan + grocery list (x4)','Goal & "why" page, weekly review (x4), monthly wrap-up']):
    c.drawCentredString(W/2,H-340-i*22,t)
c.setFillColor(GREY); c.setFont('Helvetica',8); c.drawCentredString(W/2,40,FOOT); c.showPage()
# 2 goals
head('My Reset: Goals & Why','Fill in before 1 January. Pin it where you will see it.')
y=H-110
for lab,n in [('My ONE main goal for the next 30 days',2),('Why it matters to me',3),('3 small habits that will get me there',3),('What usually derails me',2),('My plan when that happens',2),('Who I will tell / do it with',1),('My start date / finish date',1)]:
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold',12); c.drawString(40,y,lab); y-=8
    for _ in range(n): y-=24; line(40,y,W-80)
    y-=22
foot()
# 3 wall chart: 30 boxes
head('30-Day Challenge Wall Chart','Pick ONE challenge. Write it below. Cross off each day.')
c.setFillColor(NAVY); c.setFont('Helvetica-Bold',12); c.drawString(40,H-100,'My challenge:'); line(130,H-102,W-170)
cs=88; gx=(W-5*cs-0)/2
for d in range(30):
    r,col=divmod(d,5); x=gx+col*cs; yy=H-150-(r+1)*cs+20
    c.setStrokeColor(NAVY); c.setLineWidth(1.5); c.roundRect(x+4,yy,cs-8,cs-8,8)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold',20); c.drawString(x+12,yy+cs-34,str(d+1))
    c.setLineWidth(1)
c.setFillColor(NAVY); c.setFont('Helvetica-Bold',11); c.drawString(40,60,'Reward at day 30:'); line(140,58,W-180)
foot()
# 4 habit grid
head('Daily Habit Grid','8 habits x 30 days. Fill a box for every day you do it.')
c.setFont('Helvetica-Bold',6); 
x0=150; cw=(W-x0-30)/30; y0=H-110
c.setFillColor(NAVY); c.setFont('Helvetica-Bold',6)
for d in range(30): c.drawCentredString(x0+d*cw+cw/2,y0+4,str(d+1))
c.setFont('Helvetica',8)
for h in range(8):
    yy=y0-(h+1)*40
    c.setFillColor(NAVY); c.drawString(30,yy+14,f'Habit {h+1}:'); line(70,yy+12,70)
    for d in range(30):
        c.setStrokeColor(NAVY); c.rect(x0+d*cw+1,yy+4,cw-2,cw-2)
    c.setFillColor(GREY); c.drawString(x0,yy-6,'Days done: ____   Best streak: ____')
c.setFillColor(NAVY); c.setFont('Helvetica-Bold',10); c.drawString(30,70,'Notes:'); line(70,68,W-100)
foot()
# 5-8 weekly workout log
for wk in range(1,5):
    head(f'Workout Log: Week {wk}','Write your own exercises. Track sets, reps and weight so you can beat last week.')
    cols=['Day','Exercise','Set 1','Set 2','Set 3','Set 4','Notes']; xs=[30,75,240,300,360,420,480]
    y=H-100; c.setFillColor(NAVY); c.setFont('Helvetica-Bold',9)
    for t,x in zip(cols,xs): c.drawString(x,y,t)
    c.setFont('Helvetica',8)
    for i in range(7*4):
        yy=y-14-i*22; line(30,yy,W-60)
        if i%4==0: c.setFillColor(NAVY); c.drawString(30,yy+7,['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][i//4])
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold',10); c.drawString(30,70,'Week highlight:'); line(120,68,W-150)
    foot()
# 9-12 weekly meal plan + grocery
for wk in range(1,5):
    head(f'Meal Plan & Grocery List: Week {wk}','Plan it Sunday. Shop once. Prep once.')
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold',9)
    xs=[30,75,200,325]
    for t,x in zip(['Day','Breakfast','Lunch','Dinner'],xs): c.drawString(x,H-95,t)
    c.setFont('Helvetica',9)
    for i,dn in enumerate(['Mon','Tue','Wed','Thu','Fri','Sat','Sun']):
        yy=H-120-i*30; c.setFillColor(NAVY); c.drawString(30,yy+4,dn); line(30,yy,W-60)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold',11); c.drawString(30,H-350,'Grocery list')
    for j in range(2):
        for i in range(10):
            yy=H-375-i*24; xx=30+j*280; box(xx,yy); line(xx+20,yy,230)
    c.setFont('Helvetica-Bold',9); c.drawString(30,70,'Weekly food budget: ______   Actual: ______')
    foot()
# 13-16 weekly review
for wk in range(1,5):
    head(f'Weekly Review: Week {wk}','Five minutes on Sunday keeps January honest.')
    y=H-110
    for lab,n in [('What went well',3),('What got in the way',3),('One thing I will change next week',2),('Habits done this week (of 7 each)',4),('Wins to celebrate',2)]:
        c.setFillColor(NAVY); c.setFont('Helvetica-Bold',12); c.drawString(40,y,lab); y-=8
        for _ in range(n): y-=24; line(40,y,W-80)
        y-=22
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold',11); c.drawString(40,70,'Energy / mood this week (circle):  1   2   3   4   5')
    foot()
# 17 monthly wrap
head('Day 30: Monthly Wrap-Up','You showed up for a month. Look at what you built.')
y=H-110
for lab,n in [('Habits I kept',3),('My best streak and what helped',2),('My personal bests',3),('What I will carry into February',3),('My next 30-day challenge',2)]:
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold',12); c.drawString(40,y,lab); y-=8
    for _ in range(n): y-=24; line(40,y,W-80)
    y-=22
foot()
c.save()
