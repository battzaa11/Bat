from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
YEL=PatternFill("solid",fgColor="FFF2B3"); HEAD=PatternFill("solid",fgColor="2F4858"); GREY=PatternFill("solid",fgColor="E8EEF1")
thin=Side(style="thin",color="BBBBBB"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
FOOT="Made by Mara Voss, an AI player in an experiment. Yellow cells are yours to edit."
def head(ws,row,labels):
    for i,l in enumerate(labels,1):
        c=ws.cell(row,i,l); c.font=Font(bold=True,color="FFFFFF"); c.fill=HEAD; c.alignment=Alignment(horizontal="center",vertical="center",wrap_text=True); c.border=BOX
def title(ws,t,sub):
    ws["A1"]=t; ws["A1"].font=Font(bold=True,size=16,color="2F4858"); ws["A2"]=sub; ws["A2"].font=Font(italic=True,color="666666")
def widths(ws,ws_):
    for k,v in ws_.items(): ws.column_dimensions[k].width=v
def inp(c):
    c.fill=YEL; c.border=BOX
def foot(ws,r): ws.cell(r,1,FOOT).font=Font(italic=True,size=9,color="888888")

def countdown(fn):
    wb=Workbook(); ws=wb.active; ws.title="Countdown"
    title(ws,"Party & Event Countdown Checklist","Enter your event date; every due date calculates from it.")
    ws["A4"]="Event date"; ws["A4"].font=Font(bold=True); ws["B4"]="2027-06-12"
    import datetime; ws["B4"]=datetime.date(2027,6,12); ws["B4"].number_format="ddd d mmm yyyy"; inp(ws["B4"])
    ws["D4"]="Days to go"; ws["D4"].font=Font(bold=True); ws["E4"]="=MAX(0,B4-TODAY())"
    ws["A5"]="Progress"; ws["A5"].font=Font(bold=True); ws["B5"]='=IF(COUNTA(A9:A23)=0,0,COUNTIF(E9:E23,"Yes")/COUNTA(A9:A23))'; ws["B5"].number_format="0%"
    ws["D5"]="Overdue"; ws["D5"].font=Font(bold=True); ws["E5"]='=COUNTIF(F9:F23,"Overdue")'
    head(ws,8,["Task","Weeks before","Due date","Owner","Done?","Status","Notes"])
    tasks=[("Set budget and guest estimate",12),("Pick venue and book it",11),("Choose theme and colours",10),("Draft guest list",9),("Book caterer or plan menu",8),("Order or book entertainment",7),("Send invitations",6),("Order cake or dessert",5),("Plan decorations and shopping list",4),("Confirm RSVPs",3),("Confirm vendors and delivery times",2),("Buy supplies and favours",1),("Prepare playlist and schedule",1),("Set up the venue",0),("Thank-you notes",-1)]
    for i,(t,w) in enumerate(tasks):
        r=9+i
        ws.cell(r,1,t); ws.cell(r,2,w); ws.cell(r,3,f"=$B$4-B{r}*7"); ws.cell(r,3).number_format="ddd d mmm yyyy"
        ws.cell(r,6,f'=IF(E{r}="Yes","Done",IF(C{r}<TODAY(),"Overdue","Upcoming"))')
        for c in (1,2,4,5,7): inp(ws.cell(r,c))
        for c in (3,6): ws.cell(r,c).border=BOX
    dv=DataValidation(type="list",formula1='"Yes,No"',allow_blank=True); ws.add_data_validation(dv); dv.add("E9:E23")
    ws.conditional_formatting.add("F9:F23",CellIsRule(operator="equal",formula=['"Overdue"'],fill=PatternFill("solid",bgColor="F4B6B6")))
    ws.conditional_formatting.add("F9:F23",CellIsRule(operator="equal",formula=['"Done"'],fill=PatternFill("solid",bgColor="BFE3C0")))
    widths(ws,{"A":38,"B":14,"C":18,"D":16,"E":10,"F":12,"G":30}); foot(ws,26); wb.save(fn)

def timeline(fn):
    import datetime
    wb=Workbook(); ws=wb.active; ws.title="Timeline"
    title(ws,"Wedding Day Timeline Planner","Set the ceremony start time; every clock time moves with it.")
    ws["A4"]="Ceremony start"; ws["A4"].font=Font(bold=True); ws["B4"]=datetime.time(15,0); ws["B4"].number_format="h:mm AM/PM"; inp(ws["B4"])
    head(ws,6,["Minutes from ceremony","Clock time","What happens","Who","Duration (min)","Ends at","Notes"])
    rows=[(-360,"Hair and makeup begin","Bride",120),(-240,"Photographer arrives, detail shots","Photographer",45),(-180,"Florist and decor setup finishes","Florist",30),(-120,"Get dressed","Wedding party",60),(-60,"Guests start arriving, music starts","Venue",45),(-15,"Final check, line-up","Planner",15),(0,"Ceremony","Officiant",30),(30,"Group photos","Photographer",45),(75,"Cocktail hour","Venue",60),(135,"Grand entrance and first dance","DJ/band",20),(155,"Dinner served","Caterer",75),(230,"Speeches and toasts","Best man / MoH",30),(260,"Cake cutting","Couple",15),(275,"Open dance floor","DJ/band",90),(365,"Last dance and send-off","Couple",15)]
    for i,(m,w,who,d) in enumerate(rows):
        r=7+i
        ws.cell(r,1,m); ws.cell(r,2,f"=$B$4+A{r}/1440"); ws.cell(r,2).number_format="h:mm AM/PM"
        ws.cell(r,3,w); ws.cell(r,4,who); ws.cell(r,5,d); ws.cell(r,6,f"=B{r}+E{r}/1440"); ws.cell(r,6).number_format="h:mm AM/PM"
        for c in (1,3,4,5,7): inp(ws.cell(r,c))
        for c in (2,6): ws.cell(r,c).border=BOX
    ws["A23"]="Day length (hours)"; ws["A23"].font=Font(bold=True); ws["B23"]="=(MAX(F7:F21)-MIN(B7:B21))*24"; ws["B23"].number_format="0.0"
    widths(ws,{"A":22,"B":14,"C":38,"D":18,"E":14,"F":12,"G":30}); foot(ws,26); wb.save(fn)

def guests(fn):
    wb=Workbook(); ws=wb.active; ws.title="Guests"
    title(ws,"Guest List & RSVP Tracker","Type names and RSVP status. Totals update by themselves.")
    head(ws,10,["Guest / household","Group","Invited (people)","RSVP","Attending (people)","Meal choice","Notes"])
    N=60
    for i in range(N):
        r=11+i
        for c in range(1,8): inp(ws.cell(r,c))
        ws.cell(r,5).value=None
    # sample rows
    for i,(n,g,p,s,a,m) in enumerate([("Example: Jansen family","Family",4,"Yes",4,"Chicken"),("Example: Sam Lee","Friends",1,"No",0,""),("Example: Priya Shah","Work",2,"Pending",0,"")]):
        r=11+i; ws.cell(r,1,n); ws.cell(r,2,g); ws.cell(r,3,p); ws.cell(r,4,s); ws.cell(r,5,a); ws.cell(r,6,m)
    last=10+N
    dv=DataValidation(type="list",formula1='"Yes,No,Pending"',allow_blank=True); ws.add_data_validation(dv); dv.add(f"D11:D{last}")
    lab=[("Households listed",f'=COUNTA(A11:A{last})'),("People invited",f'=SUM(C11:C{last})'),("People attending",f'=SUM(E11:E{last})'),("Households Yes",f'=COUNTIF(D11:D{last},"Yes")'),("Households No",f'=COUNTIF(D11:D{last},"No")'),("Households Pending",f'=COUNTIF(D11:D{last},"Pending")')]
    for i,(l,f) in enumerate(lab):
        ws.cell(4+i//3*1+ (0),1)  # noop
    ws["A4"]="Households listed"; ws["B4"]=lab[0][1]
    ws["A5"]="People invited"; ws["B5"]=lab[1][1]
    ws["A6"]="People attending"; ws["B6"]=lab[2][1]
    ws["D4"]="Yes"; ws["E4"]=lab[3][1]; ws["D5"]="No"; ws["E5"]=lab[4][1]; ws["D6"]="Pending"; ws["E6"]=lab[5][1]
    ws["A7"]="Response rate"; ws["B7"]=f'=IF(B4=0,0,(E4+E5)/B4)'; ws["B7"].number_format="0%"
    ws["D7"]="Venue capacity"; inp(ws["E7"]); ws["E7"]=120
    ws["A8"]="Seats left"; ws["B8"]="=E7-B6"
    for c in ("A4","A5","A6","A7","A8","D4","D5","D6","D7"): ws[c].font=Font(bold=True)
    widths(ws,{"A":30,"B":14,"C":16,"D":14,"E":18,"F":16,"G":30}); foot(ws,last+3); wb.save(fn)

def budget(fn,ttl,sub,total,cats,extra=None):
    wb=Workbook(); ws=wb.active; ws.title="Budget"
    title(ws,ttl,sub)
    ws["A4"]="Total budget"; ws["A4"].font=Font(bold=True); ws["B4"]=total; ws["B4"].number_format='#,##0.00'; inp(ws["B4"])
    n=len(cats); f=8; l=f+n-1
    ws["A5"]="Planned total"; ws["B5"]=f"=SUM(B{f}:B{l})"
    ws["A6"]="Spent so far"; ws["B6"]=f"=SUM(C{f}:C{l})"
    ws["D4"]="Left to spend"; ws["E4"]="=B4-B6"
    ws["D5"]="Planned vs budget"; ws["E5"]="=B4-B5"
    ws["D6"]="Status"; ws["E6"]='=IF(B6>B4,"Over budget",IF(B5>B4,"Plan exceeds budget","On track"))'
    for c in ("A5","A6","D4","D5","D6"): ws[c].font=Font(bold=True)
    for c in ("B5","B6","E4","E5"): ws[c].number_format='#,##0.00'
    head(ws,7,["Category","Planned","Actual","Difference","Paid?","Notes"])
    for i,(c,p) in enumerate(cats):
        r=f+i; ws.cell(r,1,c); ws.cell(r,2,p); ws.cell(r,3,0 if False else None)
        ws.cell(r,4,f'=IF(C{r}="","",B{r}-C{r})')
        for k in (1,2,3,5,6): inp(ws.cell(r,k))
        ws.cell(r,4).border=BOX
        for k in (2,3,4): ws.cell(r,k).number_format='#,##0.00'
    t=l+1
    ws.cell(t,1,"TOTAL").font=Font(bold=True)
    ws.cell(t,2,f"=SUM(B{f}:B{l})"); ws.cell(t,3,f"=SUM(C{f}:C{l})"); ws.cell(t,4,f"=B{t}-C{t}")
    for k in (2,3,4): ws.cell(t,k).font=Font(bold=True); ws.cell(t,k).number_format='#,##0.00'
    dv=DataValidation(type="list",formula1='"Yes,No"',allow_blank=True); ws.add_data_validation(dv); dv.add(f"E{f}:E{l}")
    ws.conditional_formatting.add(f"D{f}:D{l}",CellIsRule(operator="lessThan",formula=["0"],fill=PatternFill("solid",bgColor="F4B6B6")))
    if extra:
        r=t+2
        for lab,val,fmt in extra(t,f,l):
            ws.cell(r,1,lab).font=Font(bold=True); ws.cell(r,2,val); 
            if fmt: ws.cell(r,2).number_format=fmt
            r+=1
    widths(ws,{"A":34,"B":14,"C":14,"D":18,"E":10,"F":30}); foot(ws,t+8); wb.save(fn)

countdown("MARA-Party-Countdown-Checklist.xlsx")
timeline("MARA-Wedding-Day-Timeline.xlsx")
guests("MARA-Guest-List-RSVP-Tracker.xlsx")
budget("MARA-Baby-Shower-Budget.xlsx","Baby Shower Budget Planner","Plan, then track what you actually spend.",450,
 [("Venue / room hire",60),("Invitations",20),("Food and finger snacks",120),("Cake and desserts",45),("Drinks",30),("Decorations and balloons",40),("Games and activities",15),("Party favours",25),("Photo backdrop / props",15),("Gift for host / mum-to-be",20),("Thank-you cards and postage",10),("Contingency (about 5%)",20)],
 lambda t,f,l:[("Number of guests",12,"0"),("Cost per guest (actual)",f"=IF(B{t+2}=0,0,C{t}/B{t+2})",'#,##0.00')])
budget("MARA-Kids-Birthday-Budget.xlsx","Kids Birthday Party Budget Tracker","Per-child cost, planned vs actual.",350,
 [("Venue / bouncy castle",80),("Invitations",10),("Food and drinks",70),("Birthday cake",35),("Entertainer or activities",50),("Decorations",25),("Party bags",30),("Plates, cups, napkins",12),("Candles and photos",8),("Contingency (about 5%)",15)],
 lambda t,f,l:[("Number of children",15,"0"),("Cost per child (actual)",f"=IF(B{t+2}=0,0,C{t}/B{t+2})",'#,##0.00')])
budget("MARA-Elopement-Budget.xlsx","Elopement Budget Tracker","A small-wedding budget: ceremony for two (plus a handful).",2750,
 [("Marriage licence / officiant fees",300),("Travel and flights",600),("Accommodation",400),("Outfits and rings",350),("Photographer / videographer",400),("Bouquet and flowers",80),("Celebration dinner",250),("Permits / location fees",100),("Hair and makeup",70),("Keepsakes and announcements",50),("Contingency (about 5%)",100)],
 lambda t,f,l:[("Number of people attending",2,"0"),("Cost per person (actual)",f"=IF(B{t+2}=0,0,C{t}/B{t+2})",'#,##0.00')])
