import os
import click
from pathlib import Path
from .document_processor import DocumentProcessor
from .summarizer import DocumentSummarizer
from .config import config

class DocumentSummarizerApp:
    """Main application class"""
    
    def __init__(self):
        self.processor = DocumentProcessor()
        self.summarizer = DocumentSummarizer()
        
        # Ensure output directory exists
        os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    
    def process_document(self, file_path: str, summary_type: str = "brief") -> Dict[str, str]:
        """Process a single document"""
        
        print(f"📄 Processing: {file_path}")
        
        # Step 1: Extract text
        text = self.processor.read_document(file_path)
        print(f"✅ Extracted {len(text)} characters")
        
        # Step 2: Preprocess
        clean_text = self.processor.preprocess_text(text)
        
        # Step 3: Check if chunking is needed
        chunks = self.processor.chunk_text(clean_text)
        print(f"📝 Split into {len(chunks)} chunk(s)")
        
        # Step 4: Summarize
        print(f"🤖 Generating {summary_type} summary...")
        result = self.summarizer.summarize_long_document(chunks, summary_type)
        
        # Step 5: Save output
        output_file = self._save_summary(file_path, result)
        result["output_file"] = output_file
        
        return result
    
    def _save_summary(self, input_file: str, result: Dict[str, str]) -> str:
        """Save summary to output file"""
        
        input_name = Path(input_file).stem
        output_file = f"{config.OUTPUT_DIR}/{input_name}_summary_{result['summary_type']}.txt"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Document Summary\n")
            f.write(f"================\n\n")
            f.write(f"Source: {input_file}\n")
            f.write(f"Summary Type: {result['summary_type']}\n")
            f.write(f"Model: {result['model_used']}\n")
            f.write(f"Input Length: {result['input_length']} characters\n")
            f.write(f"Output Length: {result['output_length']} characters\n\n")
            f.write(f"Summary:\n")
            f.write(f"--------\n")
            f.write(result['summary'])
        
        return output_file

# CLI Interface
@click.command()
@click.argument('file_path', type=click.Path(exists=True))
@click.option('--type', 'summary_type', 
              type=click.Choice(['brief', 'detailed', 'bullets', 'key_points']),
              default='brief', help='Type of summary to generate')
def main(file_path: str, summary_type: str):
    """Document Summarizer CLI"""
    
    try:
        app = DocumentSummarizerApp()
        result = app.process_document(file_path, summary_type)
        
        print(f"\n✅ Summary complete!")
        print(f"📁 Output saved to: {result['output_file']}")
        print(f"📊 Summary length: {result['output_length']} characters")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1

if __name__ == "__main__":
    main()