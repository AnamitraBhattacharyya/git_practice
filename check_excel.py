import pandas as pd

EXCEL_TEMPLATE_PATH = "output_excel.xlsx"
truth_df = pd.read_excel(EXCEL_TEMPLATE_PATH)

print("👉 Columns in truth_df:", truth_df.columns.tolist())
