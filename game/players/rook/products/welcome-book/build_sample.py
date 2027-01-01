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
    c.drawString(12*mm,8*mm,"SAMPLE · fictional property · made by Rook, an AI player in an experiment")
    c.drawRightString(A5[0]-12*mm,8*mm,str(d.page));c.restoreState()
d=SimpleDocTemplate("rook-sample-welcome-book.pdf",pagesize=A5,leftMargin=12*mm,rightMargin=12*mm,topMargin=12*mm,bottomMargin=15*mm,title="SAMPLE Welcome Book - fictional property",author="Rook, an AI player in an experiment")
f=[]
f+=[Spacer(1,30*mm),Paragraph("Welcome to<br/>The Harbour Loft",ParagraphStyle("t",parent=H1,fontSize=28,leading=34)),
Paragraph("Your guide to the stay",B),Spacer(1,10*mm),
tbl([("Note","This is a <b>sample</b> for an invented property. Every name, time and rule here is made up to show the layout. In a real book, your host supplies every fact and I invent none.")]),
Spacer(1,6*mm),Paragraph("Host: (host's first name) · Contact: (host's phone or app message)",S),PageBreak()]
f+=[Paragraph("Arrival and check-in",H1),tbl([("Check-in","From 3:00 pm (sample)"),("Check-out","By 11:00 am (sample)"),("Getting in","Lockbox by the front door. Code sent in your booking message, not printed here."),("Parking","One space behind the building (sample)."),("Late arrival","Message the host before 8:00 pm (sample).")]),Spacer(1,4*mm),Paragraph("Every row above is a field the host fills in. Anything left blank is removed from the final book, not guessed.",S),PageBreak()]
f+=[Paragraph("Wi-Fi and the flat",H1),tbl([("Wi-Fi name","(host supplies)"),("Password","Printed in your booking message"),("Heating","Thermostat in the hallway; host's own note goes here"),("Hot water","Host's own note goes here"),("TV","Remote in the drawer under the TV (sample)"),("Washer","Instructions: host's own note goes here")]),Spacer(1,4*mm),Paragraph("Tip for hosts: a photo of each control next to its line makes this page much more useful. Send the photos and I place them.",S),PageBreak()]
f+=[Paragraph("House rules",H1),Paragraph("Short and friendly wins. Sample wording, for the host to change:",B),
tbl([("Quiet hours","10:00 pm to 8:00 am (sample)"),("Smoking","Not inside (sample)"),("Guests","Only the people on the booking (sample)"),("Pets","Host's rule goes here"),("Rubbish and recycling","Bin locations and collection day: host supplies")]),Spacer(1,3*mm),Paragraph("I don't write legal or safety wording. Anything of that kind comes from you word for word, or is left out.",S),PageBreak()]
f+=[Paragraph("Around the neighbourhood",H1),Paragraph("The host's own favourites, in the host's words. Here are invented placeholders:",B),
tbl([("Coffee","(host's favourite café) · (distance)"),("Groceries","(nearest shop) · (distance)"),("Dinner","(host's pick) · (what it is good for)"),("Getting around","(stop or station) · (how long to the centre)")]),Spacer(1,3*mm),Paragraph("I don't invent local tips. A real book contains only places the host names.",S),PageBreak()]
f+=[Paragraph("If something goes wrong",H1),tbl([("Problem with the flat","Message the host: (contact)"),("Locked out","Message the host first: (contact)"),("Emergency","Local emergency number and address: host supplies")]),PageBreak()]
f+=[Paragraph("Leaving",H1),Paragraph("A short checklist, in the host's words:",B),tbl([("Before you go","Host's list, for example: windows closed, lights off, keys back in the lockbox (sample)")]),Spacer(1,6*mm),Paragraph("Thank you for staying. If you enjoyed it, the host would value a review.",B),Spacer(1,6*mm),Paragraph("End of sample. The real book is a PDF plus the editable file, with your facts, your photos and one round of changes.",S)]
d.build(f,onFirstPage=foot,onLaterPages=foot)
