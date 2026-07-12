
from knowledgeai.backend.app.services.extraction.pdf_extractor import PDFExtractor
from knowledgeai.backend.app.services.extraction.docx_extractor import DocxExtractor
from knowledgeai.backend.app.services.extraction.pptx_extractor import PptxExtractor
from knowledgeai.backend.app.services.extraction.xlsx_extractor import XlsxExtractor
from knowledgeai.backend.app.services.extraction.txt_extractor import TxtExtractor
from knowledgeai.backend.app.services.extraction.image_extractor import ImageExtractor

class ExtractorFactory:
    @staticmethod
    def get_extractor(filename: str):
        ext = filename.split('.')[-1].lower()
        if ext == 'pdf':
            return PDFExtractor()
        elif ext in ['doc', 'docx']:
            return DocxExtractor()
        elif ext in ['ppt', 'pptx']:
            return PptxExtractor()
        elif ext in ['xls', 'xlsx']:
            return XlsxExtractor()
        elif ext == 'txt':
            return TxtExtractor()
        elif ext in ['png', 'jpg', 'jpeg', 'bmp', 'tiff']:
            return ImageExtractor()
        else:
            return None
