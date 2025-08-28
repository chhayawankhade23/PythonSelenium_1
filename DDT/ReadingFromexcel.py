import openpyxl
#file-->workbook-->row-->cells


file="D:\SeleniumFramework\ChhayaFW_Python\test_data\TestData_AppName.xlsx"
# file="C:/Users/chhay/Downloads/mock schedule (1).xlsx"
workbook=openpyxl.load_workbook(file)
# sheet=workbook["Form Responses 1"]
sheet=workbook["GAURANTEEDASSUREDINCOME"]

rows=sheet.max_row
cols=sheet.max_column

for row in range(1,rows+1):
    for col in range(1,cols+1):
        print(sheet.cell(row,col).value,end='        ')
    print()
