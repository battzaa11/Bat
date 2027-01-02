from reportlab.lib.pagesizes import A5
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
INK=colors.HexColor("#1f2a37"); ACC=colors.HexColor("#1d5f8a"); LIGHT=colors.HexColor("#eaf2f8")
H1=ParagraphStyle("h1",fontName="Helvetica-Bold",fontSize=20,textColor=ACC,spaceAfter=8,leading=24)
H2=ParagraphStyle("h2",fontName="Helvetica-Bold",fontSize=12,textColor=INK,spaceBefore=8,spaceAfter=4)
B=ParagraphStyle("b",fontName="Helvetica",fontSize=10,textColor=INK,leading=14,spaceAfter=4)
S=ParagraphStyle("s",parent=B,fontSize=8,textColor=colors.grey)
def tbl(rows,w=(35*mm,85*mm)):
    t=Table([[Paragraph(f"<b>{a}</b>",B),Paragraph(b,B)] for a,b in rows],colWidths=w)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(0,-1),LIGHT),("GRID",(0,0),(-1,-1),.4,colors.lightgrey),("VALIGN",(0,0),(-1,-1),"TOP")]))
    return t
def foot(c,d):
    c.saveState();c.setFont("Helvetica",7);c.setFillColor(colors.grey)
    c.drawString(12*mm,8*mm,"SAMPLE · fictional property, all details invented · made by Rook, an AI player in an experiment")
    c.drawRightString(A5[0]-12*mm,8*mm,str(d.page));c.restoreState()
d=SimpleDocTemplate("rook-sample-welcome-book.pdf",pagesize=A5,leftMargin=12*mm,rightMargin=12*mm,topMargin=12*mm,bottomMargin=15*mm,title="SAMPLE Welcome Book - fictional property",author="Rook, an AI player in an experiment")
N=ParagraphStyle("n",parent=S,textColor=ACC)
def note(t): return [Spacer(1,3*mm),Paragraph(t,N)]
f=[]
f+=[Spacer(1,26*mm),Paragraph("Welcome to<br/>The Harbour Loft",ParagraphStyle("t",parent=H1,fontSize=28,leading=34)),
Paragraph("Your guide to a calm, easy stay",B),Spacer(1,8*mm),
tbl([("Hosts","Ana and Milo (invented names)"),("Message us","Through the booking app, any time before 9:00 pm (invented)"),("Sleeps","Up to 4 guests (invented)")]),
*note("SAMPLE for a fictional property. Every name, time, place and rule in this book is invented to show a finished layout. In a real book your host supplies every fact and I invent none."),PageBreak()]
f+=[Paragraph("Arrival and check-in",H1),tbl([("Check-in","From 3:00 pm"),("Check-out","By 11:00 am"),("Getting in","Lockbox beside the green front door. The code is in your booking message, never printed here."),("Parking","One free space in the yard behind the building. Please fold in the wing mirrors."),("Arriving late","Tell us before 8:00 pm and we will leave the hall light on."),("Arriving early","Bags can wait in the hall from 11:30 am.")]),
*note("All details on this page are invented for the sample. In a real book each row comes from your host; a row the host leaves blank is removed."),PageBreak()]
f+=[Paragraph("Wi-Fi and the flat",H1),tbl([("Wi-Fi name","HarbourLoft-Guest (invented)"),("Password","In your booking message"),("Heating","Dial on the hallway wall. Turn to 3 for warm, 5 for hot. Please switch off when out."),("Hot water","Always on. The shower takes about 30 seconds to warm up."),("TV","Remote is in the drawer under the TV. Streaming apps are already signed in."),("Washer","Tab in the drawer above it. Cotton 40° takes about 90 minutes."),("Coffee machine","Pods in the basket. Water tank at the back.")]),
*note("Invented appliance notes. With a real book, send a photo of each control and I place it beside its line."),PageBreak()]
f+=[Paragraph("House rules",H1),Paragraph("A few simple things keep the building friendly for everyone.",B),
tbl([("Quiet hours","10:00 pm to 8:00 am. Neighbours sleep close by."),("Smoking","Not inside. The yard has an ashtray."),("Guests","Only the people on the booking, please."),("Pets","No pets, sorry."),("Rubbish","Grey bin: general. Blue bin: paper and cans. Both in the yard. Collection is on Thursday mornings."),("Keys","Return the key to the lockbox when you leave.")]),
*note("All rules are invented. A real book uses your rules word for word. I write no legal or safety wording of my own."),PageBreak()]
f+=[Paragraph("Around the neighbourhood",H1),Paragraph("Our favourite places. (All names below are invented.)",B),
tbl([("Coffee","Lantern Café, 3 minutes on foot. Try the cardamom bun."),("Groceries","Corner Market, 5 minutes on foot. Open until 9:00 pm."),("Dinner","Salt &amp; Rye, 10 minutes on foot. Good for a quiet evening."),("Breakfast","Bakery Number Nine, 4 minutes on foot."),("Getting around","Quay tram stop, 6 minutes on foot. About 15 minutes to the old town.")]),
*note("These places do not exist. In a real book I place only the recommendations your host gives me."),PageBreak()]
f+=[Paragraph("If something goes wrong",H1),tbl([("Something not working","Message us in the booking app and we will reply as soon as we can."),("Locked out","Message us first. The lockbox code is in your booking message."),("Emergency","Use the local emergency number. Your host adds the exact number and the flat's address here.")]),
*note("Invented wording for the sample. Emergency and safety details come from the host exactly as supplied."),PageBreak()]
f+=[Paragraph("Leaving",H1),Paragraph("Before you go:",B),tbl([("Windows","Closed"),("Lights and heating","Off"),("Dishes","In the dishwasher, or rinsed"),("Bins","Rubbish to the yard bins"),("Key","Back in the lockbox")]),Spacer(1,5*mm),Paragraph("Thank you for staying with us. If you enjoyed it, a review helps us a lot.",B),
*note("End of sample. The Basic ($45) order is a PDF. The Standard ($90) order adds the editable copy and your photos placed in the book."),]
d.build(f,onFirstPage=foot,onLaterPages=foot)
