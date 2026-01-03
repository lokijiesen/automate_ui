import csv
from openpyxl  import load_workbook
class Csv_Data:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_csv(self):
        command_line=[]
        flags_=False
        with open(self.file_path, 'r',encoding='UTF-8-SIG') as file:
            reader = csv.reader(file)
            for row in reader:
                if 'Charge/Discharge' in row and 'Temperature(C)' in row:
                    flags_=True
                    continue
                if flags_:
                    command_line.append(row)
        return command_line

    def read_xlsx(self):
        wb = load_workbook(self.file_path)
        sheet = wb.active
        command_line=[]
        for row in sheet.iter_rows():
            command_line.append([cell.value for cell in row])
        return command_line

# file_path='./auto_test_plan.csv'
# file_path='./autop_test_plan.xlsx'
# for i in Csv_Data(file_path).read_xlsx():
#     print(i)