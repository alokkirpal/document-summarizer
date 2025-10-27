import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration settings for the document summarizer"""
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    DEFAULT_MODEL = os.getenv('DEFAULT_MODEL', 'gpt-3.5-turbo')
    MAX_TOKENS = int(os.getenv('MAX_TOKENS', '1000'))
    TEMPERATURE = float(os.getenv('TEMPERATURE', '0.3'))
    
    # File paths
    DATA_DIR = "data"
    OUTPUT_DIR = "output"
    
    # Document processing settings
    MAX_CHUNK_SIZE = 4000  # Characters per chunk for long documents
    CHUNK_OVERLAP = 200    # Overlap between chunks
    
    # Supported file types
    SUPPORTED_EXTENSIONS = ['.txt', '.pdf', '.docx']
    
    @classmethod
    def validate(cls):
        """Validate that required configuration is present"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        return True

# Create config instance
config = Config()