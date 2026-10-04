from sheets_client import get_workbook

wb = get_workbook()
print("Workbook:", wb.title)
print("Tabs:", [ws.title for ws in wb.worksheets()])
rows = wb.worksheet("Intake_Requests").get_all_records()
print("Intake rows:", len(rows))