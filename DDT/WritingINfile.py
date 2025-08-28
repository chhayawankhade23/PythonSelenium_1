import openpyxl



file="C:\\Users\\chhay\\Downloads\\Data.xlsx"
workbook1=openpyxl.load_workbook(file)
sheet=workbook1["Sheet1"]

for r in range(1,5):
    for c in range(1,4):
        sheet.cell(r,c).value="Chhaya"

sheet1=workbook1["Sheet2"]
sheet1.cell(1,1).value=123
sheet1.cell(1,2).value="Rohit"
sheet1.cell(1,3).value="Mumbai"

sheet1.cell(2,1).value=345
sheet1.cell(2,2).value="Virat"
sheet1.cell(2,3).value="Delhi"

sheet1.cell(3,1).value=567
sheet1.cell(3,2).value="MSD"
sheet1.cell(3,3).value="Ranchi"
workbook1.save(file)