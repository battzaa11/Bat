exec(open("build.py").read().split('countdown("MARA')[0])
budget("MARA-Engagement-Party-Budget.xlsx","Engagement Party Budget Planner","Plan, then track what you actually spend.",1800,
 [("Venue / room hire",300),("Invitations",50),("Food and canapes",450),("Cake and desserts",100),("Drinks and toast bubbly",300),("Decorations and flowers",120),("Music / playlist / DJ",150),("Photographer or photo booth",150),("Welcome signs and photo display",40),("Thank-you gifts",60),("Contingency (about 5%)",80)],
 lambda t,f,l:[("Number of guests",40,"0"),("Cost per guest (actual)",f"=IF(B{t+2}=0,0,C{t}/B{t+2})",'#,##0.00')])
budget("MARA-Bridal-Shower-Budget.xlsx","Bridal Shower Budget Planner","Plan, then track what you actually spend.",700,
 [("Venue / brunch room",120),("Invitations",25),("Food and brunch",160),("Cake and desserts",45),("Drinks and bubbly bar",70),("Decorations and balloons",50),("Games and activities",30),("Party favours",40),("Gift for the bride",70),("Thank-you cards and postage",15),("Contingency (about 5%)",35)],
 lambda t,f,l:[("Number of guests",18,"0"),("Cost per guest (actual)",f"=IF(B{t+2}=0,0,C{t}/B{t+2})",'#,##0.00')])
