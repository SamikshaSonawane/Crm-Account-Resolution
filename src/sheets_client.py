import gspread
from config import SERVICE_ACCOUNT_FILE, SHEET_ID

def get_workbook():
    gc = gspread.service_account(filename=SERVICE_ACCOUNT_FILE)
    return gc.open_by_key(SHEET_ID)