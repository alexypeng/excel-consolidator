import pandas as pd
from pathlib import Path
import sys

def consolidate_files():
    try:
        if getattr(sys, 'frozen', False):
            current_dir = Path(sys.executable).parent
        else:
            current_dir = Path(__file__).parent
        
        files = list(current_dir.glob('*.xlsx'))
        
        if not files:
            print("No Excel files found in the current directory!")
            return
        
        print(f"Found {len(files)} Excel file(s)")
        
        dfs = [pd.read_excel(file, sheet_name='Overview (2)', skiprows=5) for file in files]
        
        consolidated_df = pd.concat(dfs, ignore_index=True)
        consolidated_df = consolidated_df.drop_duplicates()
        consolidated_df.columns = consolidated_df.columns.str.replace(r'^Unnamed:\s*\d+$', '', regex=True)
        
        output = current_dir / 'consolidated_file.xlsx'
        consolidated_df.to_excel(output, index=False)
    
    except Exception as e:
        print(f"Error: {e}")
        
if __name__ == '__main__':
    consolidate_files()
    