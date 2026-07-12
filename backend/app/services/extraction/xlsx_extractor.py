
import openpyxl

class XlsxExtractor:
    @staticmethod
    def extract_text(file_path: str) -> str:
        text = ""
        try:
            wb = openpyxl.load_workbook(file_path, data_only=True)
            for sheet in wb.sheetnames:
                ws = wb[sheet]
                for row in ws.iter_rows(values_only=True):
                    text += " ".join([str(cell) for cell in row if cell is not None]) + "\n"
        except Exception as e:
            print(f"Error extracting XLSX: {e}")
        return text
