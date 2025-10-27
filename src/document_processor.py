import os
from pathlib import Path
from typing import List, Optional
# Fix the config import to work both ways
try:
    from .config import config
except ImportError:
    # If relative import fails, try absolute import
    from config import config

# Try to import the dependencies with error handling
try:
    import PyPDF2
except ImportError:
    print("PyPDF2 not installed. Run: pip install PyPDF2")
    PyPDF2 = None

try:
    import docx
except ImportError:
    print("python-docx not installed. Run: pip install python-docx")
    docx = None


class DocumentProcessor:
    """Handles document reading and text extraction"""
    
    def __init__(self):
        self.supported_extensions = config.SUPPORTED_EXTENSIONS
    
    def read_document(self, file_path: str) -> str:
        """Read and extract text from various document formats"""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        extension = path.suffix.lower()
        if extension not in self.supported_extensions:
            raise ValueError(f"Unsupported file type: {extension}")
        
        if extension == '.txt':
            return self._read_txt(file_path)
        elif extension == '.pdf':
            return self._read_pdf(file_path)
        elif extension == '.docx':
            return self._read_docx(file_path)
    
    def _read_txt(self, file_path: str) -> str:
        """Read plain text file"""
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    
    def _read_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        text = ""
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text
    
    def _read_docx(self, file_path: str) -> str:
        """Extract text from Word document"""
        doc = docx.Document(file_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    
    def chunk_text(self, text: str, chunk_size: int = None) -> List[str]:
        """Split long text into manageable chunks"""
        if chunk_size is None:
            chunk_size = config.MAX_CHUNK_SIZE
        
        # Handle empty or very short text
        if not text or len(text) <= chunk_size:
            return [text] if text else [""]
        
        chunks = []
        overlap = config.CHUNK_OVERLAP
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = min(start + chunk_size, text_length)  # Ensure end doesn't exceed text length
            
            # Try to break at sentence boundaries if we're not at the end of text
            if end < text_length:
                # Look for sentence endings near the chunk boundary
                search_start = max(end - 100, start)  # Don't go before current chunk start
                for i in range(end - 1, search_start - 1, -1):  # Search backwards from end-1
                    if i < text_length and text[i] in '.!?':
                        end = i + 1
                        break
            
            # Extract chunk and add to list
            chunk = text[start:end]
            if chunk:  # Only add non-empty chunks
                chunks.append(chunk)
            
            # Move start position for next chunk
            if end >= text_length:
                break  # We've reached the end
            
            start = max(end - overlap, start + 1)  # Ensure we always progress
        
        return chunks if chunks else [text]  # Always return at least one chunk
    
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess text"""
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = ' '.join(text.split())
        
        # Remove special characters that might confuse the LLM
        # Add more preprocessing as needed
        
        return text