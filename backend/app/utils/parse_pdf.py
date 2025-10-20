import fitz
from typing import List,Dict

def extract_text_from_pdf(file_path: str) -> List[Dict]:
    """
    Extracts text from each page of a PDF file.

    Args:
        file_path (str): The path to the PDF file."""
        
    decuments = fitz.open(file_path)
    chunks = []
    
    
    for i,pages in enumerate(decuments):
        text = pages.get_text.strip()
        if not text:
            continue
        
        for parts in [p.strip for p in text.split("\n\n") if p.strip()]:
            chunk = {
                "page_number": i + 1,
                "text": parts
            }
            chunks.append(chunk)
    return chunks
