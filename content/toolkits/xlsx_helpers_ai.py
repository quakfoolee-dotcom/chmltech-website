from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.drawing.image import Image as XLImage
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule, DataBarRule
from openpyxl.comments import Comment
from openpyxl.styles import Protection
from openpyxl.worksheet.hyperlink import Hyperlink

LOGO = '/home/claude/quakfoolee-dotcom/chmltech-website/assets/img/chmltech-logo.png'
OUT = '/mnt/user-data/outputs/Chmltech_Digital_AI_Adoption_Toolkit_V1.xlsx'
VER = 'V1 · December 2026'

NAVY, BLUE, GREEN, GDK = '0B2A5A', '0B6FA4', '8DC63F', '4D7F12'
PAPER, LINE, INPUT, MUTED = 'F6F5F1', 'D9D5CA', 'FFF7D6', '5A6475'
F = 'Arial'

def font(**k):
    k.setdefault('name', F); k.setdefault('size', 10); return Font(**k)
def fill(c): return PatternFill('solid', start_color=c, end_color=c)
thin = Side(style='thin', color=LINE)
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')
CENTER = Alignment(horizontal='center', vertical='center', wrap_text=True)

wb = Workbook()

def sheet(name, widths, title, sub):
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False
    for col, w in widths.items(): ws.column_dimensions[col].width = w
    last = max(widths)
    ws.merge_cells(f'A1:{last}1'); ws.merge_cells(f'A2:{last}2')
    ws['A1'] = title; ws['A1'].font = font(size=16, bold=True, color='FFFFFF'); ws['A1'].fill = fill(NAVY)
    ws['A1'].alignment = Alignment(vertical='center', indent=1)
    ws.row_dimensions[1].height = 34
    ws['A2'] = sub; ws['A2'].font = font(size=10, color='FFFFFF'); ws['A2'].fill = fill(NAVY)
    ws['A2'].alignment = Alignment(vertical='center', indent=1, wrap_text=True)
    ws.row_dimensions[2].height = 30
    ws.oddFooter.left.text = 'Chmltech Digital and AI Adoption Toolkit · chmltech.com/digital-ai-adoption-toolkit'
    ws.oddFooter.right.text = 'Page &P of &N'
    ws.oddFooter.left.size = ws.oddFooter.right.size = 8
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws

def hdr(ws, row, labels, start=1):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=start + i, value=l)
        c.font = font(bold=True, color='FFFFFF'); c.fill = fill(BLUE); c.alignment = CENTER; c.border = BOX
    ws.row_dimensions[row].height = 30

def inp(c, center=False):
    c.fill = fill(INPUT); c.font = font(color='0000FF'); c.border = BOX; c.protection = Protection(locked=False)
    c.alignment = CENTER if center else WRAP

def out(c, center=False, bold=False):
    c.font = font(bold=bold); c.border = BOX; c.alignment = CENTER if center else WRAP

def section(ws, ref, text, color=NAVY):
    ws[ref] = text; ws[ref].font = font(size=12, bold=True, color=color)

def dv_list(ws, items, rng, prompt=None):
    dv = DataValidation(type='list', formula1='"' + ','.join(items) + '"', allow_blank=True)
    if prompt: dv.prompt = prompt; dv.showInputMessage = True
    dv.error = 'Please pick a value from the list.'; dv.errorTitle = 'Not on the list'; dv.showErrorMessage = True
    ws.add_data_validation(dv); dv.add(rng)

def dv_1to(ws, n, rng):
    dv = DataValidation(type='whole', operator='between', formula1='1', formula2=str(n), allow_blank=True)
    dv.error = f'Enter a whole number from 1 to {n}.'; dv.showErrorMessage = True
    ws.add_data_validation(dv); dv.add(rng)

