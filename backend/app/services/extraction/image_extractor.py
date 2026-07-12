
import pytesseract
from PIL import Image

class ImageExtractor:
    @staticmethod
    def extract_text(file_path: str) -> str:
        try:
            image = Image.open(file_path)
            text = pytesseract.image_to_string(image)
            return text
        except Exception as e:
            print(f"Error extracting image: {e}")
            return ""
