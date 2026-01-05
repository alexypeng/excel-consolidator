# xlsx Consolidator

This program consolidates xlsx files with the same columns into one xlsx file. (Executable/script must be in the same directory as the xlsx files)

### To run
Install consolidate_excel.py and pyproject.toml and run ```uv sync```.

### To generate a .exe file
Run ```uv run pyinstaller --onefile --name ExcelConsolidator consolidate_excel.py --hidden-import=pandas --hidden-import=openpyxl --hidden-import=xlrd```
