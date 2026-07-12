
class TxtExtractor:
    @staticmethod
    def extract_text(file_path: str) -> str:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error extracting TXT: {e}")
            return ""
