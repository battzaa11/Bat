exec(open("build.py").read().split('countdown("MARA')[0])
budget("MARA-New-Years-Eve-Party-Budget.xlsx","New Year's Eve Party Budget Planner","Plan, then track what you actually spend. Cost per guest included.",650,
 [("Venue / space hire",100),("Food and snacks",160),("Drinks and midnight toast",140),("Decorations, balloons, banners",50),("Music / playlist / DJ",60),("Party hats, poppers, noisemakers",25),("Games and photo booth props",20),("Fireworks or sparklers (where legal)",20),("Late-night food / breakfast",25),("Cleanup and supplies",15),("Contingency (about 5%)",30)],
 lambda t,f,l:[("Number of guests",20,"0"),("Cost per guest (actual)",f"=IF(B{t+2}=0,0,C{t}/B{t+2})",'#,##0.00')])
