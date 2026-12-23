from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L
Y=PatternFill('solid',fgColor='FFF2A8'); H=PatternFill('solid',fgColor='1F2A44'); HF=Font(bold=True,color='FFFFFF'); B=Font(bold=True)
wb=Workbook()
pl=wb.active; pl.title='Week Plan'
ml=wb.create_sheet('Meals'); gr=wb.create_sheet('Grocery List'); ig=wb.create_sheet('Ingredients')
NM=30; NI=30
# Meals: rows 5..34
ml['A1']='Meal Library — your meals (yellow = edit me)'; ml['A1'].font=Font(bold=True,size=16)
ml['A2']='Add up to 30 meals. Quantities per serving go on the Ingredients sheet, same row order.'
for i,t in enumerate(['#','Meal','Type','Calories','Protein (g)','Times planned','Cost / serving']):
    c=ml.cell(4,1+i,t); c.fill=H; c.font=HF
meals=[('Overnight oats','Breakfast',350,14),('Veggie omelette','Breakfast',300,22),('Yogurt & berries bowl','Breakfast',280,18),
('Chicken rice bowl','Lunch',520,38),('Lentil soup','Lunch',380,20),('Tuna salad wrap','Lunch',430,30),
('Sheet-pan salmon & veg','Dinner',560,36),('Turkey bean chili','Dinner',480,40),('Tofu veggie stir-fry','Dinner',450,26),
('Banana & peanut butter','Snack',220,6),('Apple slices','Snack',90,0),('Hummus & carrots','Snack',160,6)]
for r in range(NM):
    row=5+r; ml.cell(row,1,r+1)
    for c in (2,3,4,5): ml.cell(row,c).fill=Y
    ml.cell(row,6,f'=IF(B{row}="","",COUNTIF(\'Week Plan\'!$B$5:$H$8,B{row}))')
    ml.cell(row,7,f'=IF(B{row}="","",SUMPRODUCT(Ingredients!{L(2+r)}$6:{L(2+r)}$35,Ingredients!$C$6:$C$35)*0+SUMPRODUCT(Ingredients!$C$6:$C$35,Ingredients!{L(5+r)}$6:{L(5+r)}$35))')
    ml.cell(row,7).number_format='$#,##0.00'
for i,(n,t,k,p) in enumerate(meals):
    ml.cell(5+i,2,n); ml.cell(5+i,3,t); ml.cell(5+i,4,k); ml.cell(5+i,5,p)
for c,w in zip('ABCDEFG',[5,28,12,10,12,14,14]): ml.column_dimensions[c].width=w
# Ingredients: rows 6..35 ; col A name, B unit, C price per unit, D spacer? ; matrix cols E.. (30 meals) => E..AH
ig['A1']='Ingredients & Recipes — quantity of each ingredient per serving of each meal'; ig['A1'].font=Font(bold=True,size=16)
ig['A2']='Row = ingredient, column = meal (same order as Meals sheet). Prices and quantities are sample numbers: replace with your own.'
ig['A3']='Tip: leave blank when a meal does not use the ingredient.'
for i,t in enumerate(['Ingredient','Unit','Price per unit']): c=ig.cell(5,1+i,t); c.fill=H; c.font=HF
# fix price column: use C for price, D blank
ig.cell(5,4,'').fill=H
for m in range(NM):
    c=ig.cell(5,5+m,f'=IF(Meals!B{5+m}="","",Meals!B{5+m})'); c.fill=H; c.font=HF; c.alignment=Alignment(wrap_text=True,horizontal='center')
ings=[('Rolled oats','100 g',0.30),('Milk','200 ml',0.25),('Eggs','egg',0.35),('Spinach','handful',0.40),('Greek yogurt','150 g',0.70),
('Berries','80 g',0.80),('Chicken breast','150 g',1.60),('Rice (dry)','60 g',0.20),('Broccoli','100 g',0.40),('Lentils (dry)','60 g',0.25),
('Carrots','100 g',0.20),('Canned tuna','can',1.10),('Tortilla wraps','wrap',0.40),('Salmon fillet','fillet',2.80),('Potatoes','150 g',0.25),
('Ground turkey','150 g',1.50),('Canned beans','half can',0.45),('Canned tomatoes','half can',0.50),('Firm tofu','100 g',0.90),('Peanut butter','tbsp',0.15),
('Bananas','banana',0.25),('Apples','apple',0.45),('Hummus','50 g',0.40),('Onion','onion',0.25),('Bell pepper','pepper',0.60)]
use={ # ingredient index -> {meal index: qty}
0:{0:1},1:{0:1},2:{1:3},3:{1:1,4:1},4:{2:1},5:{2:1,0:0.5},6:{3:1},7:{3:1},8:{3:1,6:1,8:1},9:{4:1},10:{4:1,11:1},11:{5:1},12:{5:1},
13:{6:1},14:{6:1},15:{7:1},16:{7:1},17:{7:1,4:0.5},18:{8:1},19:{9:1},20:{9:1},21:{10:1},22:{11:1},23:{4:0.5,7:0.5,8:0.5},24:{1:0.5,8:1}}
for r in range(NI):
    row=6+r
    for c in (1,2,3): ig.cell(row,c).fill=Y
    for m in range(NM): ig.cell(row,5+m).fill=Y
    ig.cell(row,3).number_format='$#,##0.00'
for i,(n,u,p) in enumerate(ings):
    ig.cell(6+i,1,n); ig.cell(6+i,2,u); ig.cell(6+i,3,p)
    for m,q in use.get(i,{}).items(): ig.cell(6+i,5+m,q)
ig.column_dimensions['A'].width=20; ig.column_dimensions['B'].width=10; ig.column_dimensions['C'].width=14; ig.column_dimensions['D'].width=2
for m in range(NM): ig.column_dimensions[L(5+m)].width=12
ig.row_dimensions[5].height=45
ig.freeze_panes='E6'
# Meals cost: sum over ingredients of price * qty for that meal column (E+r)
for r in range(NM):
    row=5+r; col=L(5+r)
    ml.cell(row,7).value=f'=IF(B{row}="","",SUMPRODUCT(Ingredients!$C$6:$C$35,Ingredients!{col}$6:{col}$35))'
# Week Plan rows 5..8 (Breakfast, Lunch, Dinner, Snack), cols B..H days
pl['A1']='WEEKLY MEAL-PREP PLAN'; pl['A1'].font=Font(bold=True,size=18)
pl['A2']='Pick a meal from the dropdown in each yellow cell. Totals, grocery list and cost update on their own.'
days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
pl['A4']='Slot'
for i,d in enumerate(days): pl.cell(4,2+i,d)
for c in pl[4]:
    if c.value: c.fill=H; c.font=HF; c.alignment=Alignment(horizontal='center')
slots=['Breakfast','Lunch','Dinner','Snack']
plan=[['Overnight oats','Veggie omelette','Yogurt & berries bowl','Overnight oats','Veggie omelette','Yogurt & berries bowl','Overnight oats'],
['Chicken rice bowl','Chicken rice bowl','Lentil soup','Tuna salad wrap','Chicken rice bowl','Lentil soup','Tuna salad wrap'],
['Sheet-pan salmon & veg','Turkey bean chili','Tofu veggie stir-fry','Turkey bean chili','Sheet-pan salmon & veg','Tofu veggie stir-fry','Turkey bean chili'],
['Banana & peanut butter','Apple slices','Hummus & carrots','Banana & peanut butter','Apple slices','Hummus & carrots','Banana & peanut butter']]
dv=DataValidation(type='list',formula1='=Meals!$B$5:$B$34',allow_blank=True); pl.add_data_validation(dv)
for s,n in enumerate(slots):
    pl.cell(5+s,1,n).font=B
    for d in range(7):
        c=pl.cell(5+s,2+d,plan[s][d]); c.fill=Y; c.alignment=Alignment(wrap_text=True,horizontal='center'); dv.add(c)
    pl.row_dimensions[5+s].height=34
pl['A10']='Calories'; pl['A11']='Protein (g)'; pl['A12']='Cost of the day'
for d in range(7):
    col=L(2+d); rng=f'{col}5:{col}8'
    pl.cell(10,2+d,f'=SUMPRODUCT(SUMIF(Meals!$B$5:$B$34,{rng},Meals!$D$5:$D$34))')
    pl.cell(11,2+d,f'=SUMPRODUCT(SUMIF(Meals!$B$5:$B$34,{rng},Meals!$E$5:$E$34))')
    pl.cell(12,2+d,f'=SUMPRODUCT(SUMIF(Meals!$B$5:$B$34,{rng},Meals!$G$5:$G$34))').number_format='$#,##0.00'
for r in (10,11,12): pl.cell(r,1).font=B
pl['I4']='Week'; pl['I4'].fill=H; pl['I4'].font=HF
pl['I10']='=SUM(B10:H10)'; pl['I11']='=SUM(B11:H11)'; pl['I12']='=SUM(B12:H12)'; pl['I12'].number_format='$#,##0.00'
pl['A14']='Average calories per day'; pl['B14']='=I10/7'; pl['B14'].number_format='0'
pl['A15']='Average protein per day (g)'; pl['B15']='=I11/7'; pl['B15'].number_format='0'
pl['A16']='Meals planned this week'; pl['B16']='=COUNTA(B5:H8)'
pl['A18']='Calories and protein are numbers you enter yourself. This is a planning tool, not nutrition, medical or dietary advice.'
pl.column_dimensions['A'].width=26
for c in 'BCDEFGH': pl.column_dimensions[c].width=17
pl.column_dimensions['I'].width=12
# Grocery list: rows per ingredient
gr['A1']='GROCERY LIST — built from your week plan'; gr['A1'].font=Font(bold=True,size=16)
for i,t in enumerate(['Ingredient','Unit','Qty needed','Est. cost','Got it? (X)']):
    c=gr.cell(3,1+i,t); c.fill=H; c.font=HF
for r in range(NI):
    row=4+r; ir=6+r
    gr.cell(row,1,f'=IF(Ingredients!A{ir}="","",Ingredients!A{ir})')
    gr.cell(row,2,f'=IF(Ingredients!A{ir}="","",Ingredients!B{ir})')
    gr.cell(row,3,f'=IF(Ingredients!A{ir}="","",SUMPRODUCT(Ingredients!$E$4:$AH$4,Ingredients!E{ir}:AH{ir}))')
    gr.cell(row,4,f'=IF(Ingredients!A{ir}="","",C{row}*Ingredients!C{ir})').number_format='$#,##0.00'
    gr.cell(row,5).fill=Y
gr['G3']='Total est. cost'; gr['G3'].font=B; gr['G4']='=SUM(D4:D33)'; gr['G4'].number_format='$#,##0.00'
gr['G6']='Items to buy'; gr['G6'].font=B; gr['G7']='=COUNTIF(C4:C33,">0")'
gr['A35']='Quantities are in the units shown on the Ingredients sheet (e.g. 3 x "150 g"). Prices are sample numbers: edit them.'
for c,w in zip('ABCDEG',[22,12,12,12,12,16]): gr.column_dimensions[c].width=w
# helper row: times planned per meal
ig['A4']='Times planned this week (auto)'; ig['A4'].font=B
for m in range(NM): ig.cell(4,5+m,f'=IF(Meals!B{5+m}="",0,Meals!F{5+m})')
wb.save('PIP_Meal-Prep-Planner-and-Grocery-List.xlsx')
