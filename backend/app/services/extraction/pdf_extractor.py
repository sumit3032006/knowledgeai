
import fitz  # PyMuPDF

class PDFExtractor:
    @staticmethod
    def extract_text(file_path: str) -> str:
        text = ""
        try:
            with fitz.open(file_path) as doc:
                for page in doc:
                    text += page.get_text()
        except Exception as e:
            print(f"Error extracting PDF: {e}")
        return text
