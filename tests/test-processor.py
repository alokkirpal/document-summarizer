import sys
import os

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.document_processor import DocumentProcessor

# Create test data
import os
os.makedirs("data", exist_ok=True)
with open("data/test.txt", "w") as f:
    f.write("This is a test document. It contains multiple sentences. We will use this to test our document summarizer.")

# Test the document processor
processor = DocumentProcessor()
text = processor.read_document("data/test.txt")
print("Extracted text:", text)
print("Text chunks:", processor.chunk_text(text))
#print("Text chunks:", processor.chunk_text(text, chunk_size=50))