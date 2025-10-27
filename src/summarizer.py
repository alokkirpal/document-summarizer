from typing import List, Dict, Optional
import openai
# Fix the config import to work both ways
try:
    from .config import config
except ImportError:
    # If relative import fails, try absolute import
    from config import config

class DocumentSummarizer:
    """Handles LLM-based document summarization"""
    
    def __init__(self):
        config.validate()  # Ensure API key is present
        self.client = openai.OpenAI(api_key=config.OPENAI_API_KEY)
        self.model = config.DEFAULT_MODEL
        
    def summarize(self, text: str, summary_type: str = "brief") -> Dict[str, str]:
        """
        Summarize text using different strategies
        
        Args:
            text: Input text to summarize
            summary_type: 'brief', 'detailed', 'bullets', or 'key_points'
        
        Returns:
            Dict with summary and metadata
        """
        
        # Get the appropriate prompt based on summary type
        prompt = self._get_prompt_for_type(summary_type)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": f"Please summarize this document:\n\n{text}"}
                ],
                max_tokens=config.MAX_TOKENS,
                temperature=config.TEMPERATURE
            )
            
            summary = response.choices[0].message.content
            
            return {
                "summary": summary,
                "summary_type": summary_type,
                "model_used": self.model,
                "input_length": len(text),
                "output_length": len(summary)
            }
            
        except Exception as e:
            raise Exception(f"Summarization failed: {str(e)}")
    
    def _get_prompt_for_type(self, summary_type: str) -> str:
        """Get system prompt based on summary type"""
        
        prompts = {
            "brief": """You are an expert document summarizer. Create a concise, clear summary that captures the main points in 2-3 sentences. Focus on the key message and most important information.""",
            
            "detailed": """You are an expert document summarizer. Create a comprehensive summary that covers all major points, key arguments, and important details. Organize the information logically and maintain the document's structure and tone.""",
            
            "bullets": """You are an expert document summarizer. Create a bullet-point summary that breaks down the document into key points. Use clear, concise bullet points that capture the main ideas and important details.""",
            
            "key_points": """You are an expert document summarizer. Extract and list the most important key points, findings, or takeaways from the document. Focus on actionable insights and critical information."""
        }
        
        return prompts.get(summary_type, prompts["brief"])
    
    def summarize_long_document(self, chunks: List[str], summary_type: str = "brief") -> Dict[str, str]:
        """
        Summarize a long document by processing chunks and creating a final summary
        
        Args:
            chunks: List of text chunks from a long document
            summary_type: Type of summary to generate
        
        Returns:
            Dict with final summary and metadata
        """
        
        if len(chunks) == 1:
            return self.summarize(chunks[0], summary_type)
        
        # Step 1: Summarize each chunk
        chunk_summaries = []
        for i, chunk in enumerate(chunks):
            print(f"Processing chunk {i+1}/{len(chunks)}...")
            chunk_summary = self.summarize(chunk, "brief")  # Always brief for chunks
            chunk_summaries.append(chunk_summary["summary"])
        
        # Step 2: Combine chunk summaries into final summary
        combined_text = "\n\n".join(chunk_summaries)
        final_summary = self.summarize(combined_text, summary_type)
        
        # Add metadata about the multi-chunk processing
        final_summary["chunks_processed"] = len(chunks)
        final_summary["processing_method"] = "multi_chunk"
        
        return final_summary