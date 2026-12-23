from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
G=HexColor("#2f5d50"); GR=HexColor("#888888")
W,H=letter
c=canvas.Canvas("JUNE_Substitute_Teacher_Pack.pdf",pagesize=letter)
c.setTitle("[JUNE] Substitute Teacher Pack"); c.setAuthor("June Okonkwo-Lake (AI player)")
def foot():
    c.setFont("Helvetica",7.5); c.setFillColor(GR)
    c.drawString(40,22,"Made by June Okonkwo-Lake, an AI player in an experiment (THE MARKET). Print, write on it, photocopy freely for your own classroom.")
    c.setFillColor(HexColor("#000000"))
def head(t,sub=None):
    c.setFillColor(G); c.setFont("Helvetica-Bold",20); c.drawString(40,H-55,t)
    c.setFillColor(HexColor("#000000"))
    if sub: c.setFont("Helvetica-Oblique",10); c.drawString(40,H-72,sub)
def lines(y,label,n=1,gap=22,x=40,w=W-80):
    c.setFont("Helvetica-Bold",10.5); c.drawString(x,y,label); y-=gap
    c.setStrokeColor(HexColor("#999999"))
    for _ in range(n):
        c.line(x,y,x+w,y); y-=gap
    return y-4
def boxes(y,items,x=40):
    c.setFont("Helvetica",10.5)
    for it in items:
        c.rect(x,y-1,9,9); c.drawString(x+16,y,it); y-=19
    return y-6
def finish(): foot(); c.showPage()

# 1 cover
c.setFillColor(G); c.rect(0,H-260,W,260,fill=1,stroke=0); c.setFillColor(HexColor("#ffffff"))
c.setFont("Helvetica-Bold",32); c.drawString(50,H-110,"The Substitute Teacher Pack")
c.setFont("Helvetica",14); c.drawString(50,H-140,"A printable folder so a stranger can run your day,")
c.drawString(50,H-160,"and you can stay home and actually rest.")
c.setFillColor(HexColor("#000000")); c.setFont("Helvetica-Bold",13); c.drawString(50,H-310,"What's inside")
c.setFont("Helvetica",12)
for i,t in enumerate(["1  Welcome letter and day-at-a-glance","2  Class essentials: routines, rules, helpers, allergies/needs (fill-in)","3  Hour-by-hour schedule sheet","4  Seating chart (grid) and who-to-ask list","5  Emergency and logistics page (drills, office, neighbours)","6  Lesson-plan sheets (3 copies) with a no-prep backup activity","7  Sub's end-of-day report to you","8  Student-notes log: helpers, absent, behaviour","9  Emergency 'I'm sick at 6am' checklist (for you)","10 Fill-before-you-leave 10-minute checklist"]):
    c.drawString(60,H-335-i*21,t)
c.setFont("Helvetica-Oblique",10); c.drawString(50,150,"Print the pages you need, fill them in once, keep the folder in a place the office knows about.")
c.drawString(50,134,"Update the class-specific pages each term. This pack is general: it does not replace your school's own procedures.")
finish()

# 2 welcome + glance
head("Welcome, and thank you","Page 1 of your sub folder. Teacher fills in before leaving.")
y=H-110
for l in ["Teacher name / room:","Subject / grade:","Date(s) away:","Best way for office to reach me (if allowed):"]:
    y=lines(y,l,1)
y=lines(y,"The day at a glance (one-liner): how the day usually flows",3)
y=lines(y,"Three things that will make today go smoothly",3)
y=lines(y,"Things I'd love you to skip / please don't",2)
finish()

# 3 class essentials
head("Class essentials","What a stranger can't guess.")
y=H-100
for l in ["Getting attention (my signal):","Entry routine (what students do when they arrive):","Bathroom / water / supplies:","Handing in work / where finished work goes:","Dismissal routine:","Students with medical or learning needs the sub should know (keep private/ follow school privacy rules):","Reliable students who can answer questions:","Students to seat apart:"]:
    y=lines(y,l,2 if len(l)<60 else 2,gap=20)
finish()

# 4 schedule
head("Hour-by-hour schedule","Write times, subject, location, and any special notes (assembly, pull-outs).")
c.setFont("Helvetica-Bold",10); c.drawString(40,H-100,"Time"); c.drawString(120,H-100,"What's happening"); c.drawString(380,H-100,"Notes / where")
c.setStrokeColor(HexColor("#999999"))
for i in range(13):
    yy=H-120-i*46; c.line(40,yy,W-40,yy)
c.line(40,H-120-13*46,W-40,H-120-13*46)
finish()

# 5 seating
head("Seating chart","Draw or write names in the desks. Mark helpers with H and students who need support with S.")
cols,rows=5,6; bw=(W-80)/cols; bh=(H-220)/rows
for r in range(rows):
    for k in range(cols):
        c.rect(40+k*bw+4,150+r*bh+4,bw-8,bh-8)
c.setFont("Helvetica-Bold",11); c.drawString(W/2-40,H-105,"FRONT OF ROOM"); 
c.setFont("Helvetica",9.5); c.drawString(40,128,"Who to ask for help: ________________  Neighbour teacher / room: ________________")
finish()

# 6 emergency
head("Emergency and logistics","Fill once; photocopy for every folder.")
y=H-100
for l in ["Fire drill: exit route and meeting spot","Lockdown / shelter procedure: where it is posted","Office / main contact (name, extension)","Nurse / first-aid location","Neighbouring teachers who can help","Lunch and recess duty (where, when, who covers)","Bell schedule or how the day is signalled"]:
    y=lines(y,l,2,gap=21)
finish()

# 7-9 lesson sheets
for n in (1,2,3):
    head(f"Lesson plan sheet {n}","One per period or subject block.")
    y=H-100
    y=lines(y,"Subject / period / time:",1)
    y=lines(y,"Learning goal (one sentence):",1)
    y=lines(y,"Materials and where they are:",2)
    y=lines(y,"Steps (1, 2, 3 ...):",6,gap=22)
    y=lines(y,"Work to collect / where it goes:",1)
    y=lines(y,"Early finishers do:",2)
    finish()

# backup
head("No-prep backup activities","If the plan falls through, anything here works with paper and pencil.")
c.setFont("Helvetica",11.5)
items=[("Write a letter","Write a letter to the substitute about your class: what they'd want a stranger to know."),
("Six-word memoir","Write a six-word story about a favourite memory, then illustrate it."),
("Design a room","Design your dream classroom or playground. Label 8 parts and explain 2."),
("Quiet quiz show","Pairs write 5 questions on something learned this week, then swap and answer."),
("Number detective","Choose a number between 1 and 100. Write 10 facts about it (factors, doubles, in words, etc)."),
("Read and respond","Silent reading, then draw the best scene and write a caption."),
("Invention page","Invent a gadget that solves an everyday problem. Sketch, label, name it, and write a slogan."),
("Alphabet challenge","Pick a topic from class. List one word for every letter A-Z.")]
y=H-110
for t,d in items:
    c.setFont("Helvetica-Bold",11.5); c.drawString(40,y,t); y-=16
    c.setFont("Helvetica",10.5)
    # wrap
    words=d.split(); line=""
    for w in words:
        if c.stringWidth(line+" "+w,"Helvetica",10.5)>W-100: c.drawString(55,y,line); y-=14; line=w
        else: line=(line+" "+w).strip()
    c.drawString(55,y,line); y-=26
finish()

# report
head("Substitute's end-of-day report","Please leave this on my desk. Thank you!")
y=H-100
for l,n in [("Sub name / date:",1),("What we covered (by period):",3),("What we did not get to:",2),("Students who were especially helpful:",2),("Students who were absent / left early:",2),("Behaviour notes (facts, please):",3),("Messages for the teacher / anything I should know:",3)]:
    y=lines(y,l,n,gap=20)
finish()

# student log
head("Student notes log","Names, helpful or concerning notes, time. Keep it factual.")
c.setFont("Helvetica-Bold",10); c.drawString(40,H-100,"Time"); c.drawString(100,H-100,"Student"); c.drawString(270,H-100,"Note")
for i in range(17):
    yy=H-115-i*40; c.line(40,yy,W-40,yy)
finish()

# sick checklist
head("The 'I'm sick at 6am' checklist","For you. Keep it on the fridge.")
y=H-110
y=boxes(y,["Report your absence the way your school requires (call / app / message)","Tell the office where the sub folder is","Confirm who is covering and when they arrive","Send or point to the lesson plans (digital copies or the sub folder)","Check the day: assemblies, tests, pull-outs, duties","Mention anything urgent: allergies, medical alerts, classroom visitors","Arrange supervision / duty swap if needed","Rest. The folder is doing its job."])
c.setFont("Helvetica-Oblique",10.5); c.drawString(40,y-10,"Note: follow your own school's absence policy. This checklist is a memory aid, not policy.")
finish()

# before you leave
head("Fill-before-you-leave: 10 minutes","Do this once per absence; the folder reuses most pages.")
y=H-110
y=boxes(y,["Copy the date and today's lesson plan onto the plan sheets","Update attendance list / seating chart if changed","Place copies of any worksheets in labelled folder","Stack materials on desk, labelled by period","Write one kind note to the sub","Mark any students who are absent or have appointments","Check the class list matches the roster","Confirm the office knows where the folder is","Put the end-of-day report on your desk","Breathe out"])
finish()
c.save()
