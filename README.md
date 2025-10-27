# Document Summarizer 📄✨

An intelligent document summarization tool powered by OpenAI GPT models. Supports multiple document formats and summary styles.

## Features

- 📄 **Multiple Format Support**: PDF, DOCX, TXT files
- 🤖 **AI-Powered**: Uses OpenAI GPT models for intelligent summarization
- 📝 **Multiple Summary Types**: Brief, detailed, bullet points, key points
- 🔄 **Long Document Handling**: Automatically chunks and processes large documents
- 💾 **Export Results**: Saves summaries with metadata

## Installation

### Prerequisites
- Python 3.8+
- OpenAI API key

### Setup

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/document-summarizer.git
cd document-summarizer
pip install -r requirements.txt
```

## Usage

### Command Line Interface

```bash
# Brief summary (default)
python -m src.main data/your_document.txt

# Detailed summary
python -m src.main data/your_document.pdf --type detailed

# Bullet points
python -m src.main data/your_document.docx --type bullets

# Key points
python -m src.main data/your_document.txt --type key_points
```

### Programmatic Usage

```python
from src.document_processor import DocumentProcessor
from src.summarizer import DocumentSummarizer

processor = DocumentProcessor()
summarizer = DocumentSummarizer()

text = processor.read_document("path/to/document.pdf")
chunks = processor.chunk_text(text)
result = summarizer.summarize_long_document(chunks, "brief")

print(result['summary'])
```

## Configuration

Edit `.env` file:

```
OPENAI_API_KEY=your_api_key_here
DEFAULT_MODEL=gpt-3.5-turbo
MAX_TOKENS=1000
TEMPERATURE=0.3
```

## Project Structure

```
document-summarizer/
├── src/
│   ├── config.py           # Configuration management
│   ├── document_processor.py  # Document reading & chunking
│   ├── summarizer.py       # LLM summarization logic
│   └── main.py            # CLI interface
├── tests/                 # Test files
├── data/                  # Input documents (gitignored)
├── output/                # Generated summaries (gitignored)
├── requirements.txt
└── README.md
```

## Summary Types

- **Brief:** 2-3 sentence concise summary
- **Detailed:** Comprehensive summary with all major points
- **Bullets:** Key points in bullet format
- **Key Points:** Important takeaways and insights

## Cost Considerations

Using GPT-3.5-turbo:
- ~$0.002 per 1K tokens
- Average document: $0.01 - $0.05
- Long documents with chunking: $0.10 - $0.50

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## License

MIT License

## Author

Alok Kirpal - [https://github.com/alokkirpal/](https://github.com/alokkirpal/)

## Acknowledgments

- Built with OpenAI GPT models
- Inspired by the need for quick document understanding
