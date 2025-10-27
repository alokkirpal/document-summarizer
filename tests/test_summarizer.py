import sys
import os
# Get the absolute path to the project root and add src directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)

print("Project root:", project_root)
print("Src path:", src_path)
print("Python path:", sys.path[:3])  # Show first 3 entries

from document_processor import DocumentProcessor
from summarizer import DocumentSummarizer

# Create a longer test document
test_text = """
Artificial Intelligence (AI) is transforming industries worldwide. Machine learning algorithms can now process vast amounts of data to identify patterns and make predictions. In healthcare, AI helps doctors diagnose diseases more accurately and develop personalized treatment plans. 

In the automotive industry, self-driving cars use AI to navigate roads safely. Financial institutions leverage AI for fraud detection and automated trading. The technology has also revolutionized customer service through chatbots and virtual assistants.

However, AI development raises ethical concerns about job displacement and privacy. Experts emphasize the need for responsible AI development and proper regulations to ensure the technology benefits society while minimizing risks.
"""

# Save test document
os.makedirs("data", exist_ok=True)
with open("data/ai_article.txt", "w") as f:
    f.write(test_text)

# Test the complete pipeline
try:
    # Process document
    processor = DocumentProcessor()
    text = processor.read_document("data/ai_article.txt")
    chunks = processor.chunk_text(text)
    
    print(f"📄 Document loaded: {len(text)} characters")
    print(f"📝 Split into {len(chunks)} chunks")
    
    # Summarize
    summarizer = DocumentSummarizer()
    result = summarizer.summarize_long_document(chunks, "brief")
    
    print(f"\n✅ Summary complete!")
    print(f"📊 Summary type: {result['summary_type']}")
    print(f"🤖 Model: {result['model_used']}")
    print(f"📏 Input: {result['input_length']} chars → Output: {result['output_length']} chars")
    print(f"\n📋 Summary:\n{result['summary']}")
    
except Exception as e:
    print(f"❌ Error: {e}")