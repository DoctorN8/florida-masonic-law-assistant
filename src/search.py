# search.py - Auto-generated module
"""
Search module for the Florida Masonic Law Digital Assistant
Provides unified search functionality combining embedding search and text processing
"""

import logging
from typing import List, Dict, Optional, Tuple
from pathlib import Path

try:
    from .data_loader import DataLoader
    from .embedding_indexer import EmbeddingIndexer
    from .llm_generator import LLMResponseGenerator
except ImportError:
    from data_loader import DataLoader
    from embedding_indexer import EmbeddingIndexer
    from llm_generator import LLMResponseGenerator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SearchEngine:
    """Handles search operations for the Masonic Law Digital Assistant"""

    def __init__(
        self,
        data_path: str = "data/processing_metadata.json",
        model_name: str = "all-MiniLM-L6-v2",
        index_path: str = "data/faiss_index",
        embeddings_path: str = "data/embeddings.pkl",
        use_llm: bool = True,
        llm_provider: str = "groq",
        llm_model: Optional[str] = None,
        api_key: Optional[str] = None
    ):
        """
        Initialize the SearchEngine

        Args:
            data_path (str): Path to the JSON file containing processed Masonic Law text
            model_name (str): Name of the sentence-transformer model to use
            index_path (str): Path to save/load the FAISS index
            embeddings_path (str): Path to save/load the embeddings data
            use_llm (bool): Whether to use LLM for response generation
            llm_provider (str): LLM provider ("groq" or "ollama")
            llm_model (str): LLM model to use (uses provider default if not specified)
            api_key (str): API key for provider (optional, can use env var)
        """
        self.data_loader = DataLoader(data_path)
        self.embedding_indexer = EmbeddingIndexer(
            model_name=model_name,
            index_path=index_path,
            embeddings_path=embeddings_path
        )
        self.use_llm = use_llm
        self.llm_generator = None

        if use_llm:
            try:
                self.llm_generator = LLMResponseGenerator(
                    provider=llm_provider,
                    model=llm_model,
                    api_key=api_key
                )
                logger.info(f"LLM response generator initialized ({llm_provider})")
            except Exception as e:
                logger.warning(f"Could not initialize LLM generator: {e}")
                logger.warning("Falling back to raw search results")
                self.use_llm = False

        self.is_initialized = False

    def initialize(self) -> None:
        """Initialize the search engine by loading data and creating/loading index"""
        try:
            # Load the text data
            logger.info("Loading text data...")
            self.data_loader.load_data()

            # Try to load existing index
            logger.info("Attempting to load existing index...")
            if not self.embedding_indexer.load_index():
                logger.info("Creating new index...")
                chunks = self.data_loader.get_chunks()
                self.embedding_indexer.create_embeddings(chunks)

            self.is_initialized = True
            logger.info("Search engine initialized successfully")

        except Exception as e:
            logger.error(f"Error initializing search engine: {e}")
            raise

    def search(
        self,
        query: str,
        max_results: int = 5,
        score_threshold: float = 100.0
    ) -> List[Dict]:
        """
        Search for relevant content using the query

        Args:
            query (str): Search query
            max_results (int): Maximum number of results to return
            score_threshold (float): Maximum distance threshold for relevant results

        Returns:
            List[Dict]: List of search results with text, page numbers, and metadata
        """
        if not self.is_initialized:
            raise RuntimeError("Search engine not initialized. Call initialize() first.")

        try:
            # Perform embedding search
            raw_results = self.embedding_indexer.search(query, k=max_results)

            # Process and format results
            processed_results = []
            for text_chunk, page_num, score in raw_results:
                if score > score_threshold:
                    continue

                # Get the full page content for context
                full_page_content = self.data_loader.get_page_content(page_num)

                result = {
                    "page_number": page_num,
                    "relevance_score": float(score),
                    "text_chunk": text_chunk,
                    "full_page_content": full_page_content,
                    "context": self._extract_context(text_chunk, full_page_content)
                }
                processed_results.append(result)

            return processed_results

        except Exception as e:
            logger.error(f"Error during search: {e}")
            raise

    def _extract_context(
        self,
        text_chunk: str,
        full_content: Optional[str],
        context_window: int = 200
    ) -> str:
        """
        Extract the surrounding context for a text chunk

        Args:
            text_chunk (str): The matched text chunk
            full_content (Optional[str]): The full page content
            context_window (int): Number of characters to include before and after

        Returns:
            str: Text chunk with surrounding context
        """
        if not full_content:
            return text_chunk

        try:
            # Normalize whitespace to improve matching (avoid external regex import)
            def _normalize(s: str) -> str:
                return " ".join(s.split())

            norm_full = _normalize(full_content)
            norm_chunk = _normalize(text_chunk)

            # Try to find the normalized chunk within the normalized full content
            chunk_start = norm_full.find(norm_chunk)
            if chunk_start != -1:
                # Map normalized index back to original full_content by searching
                # for the original chunk within a reasonable window around the estimate.
                approx_pos = max(0, chunk_start - 100)
                # ensure we don't go past the string bounds
                window_end = min(len(full_content), approx_pos + len(text_chunk) + 200)
                search_window = full_content[approx_pos:window_end]
                found = search_window.find(text_chunk)
                if found != -1:
                    chunk_start = approx_pos + found
                else:
                    # fallback to raw find to be safe
                    chunk_start = full_content.find(text_chunk)
            else:
                # If normalized search failed, try raw search
                chunk_start = full_content.find(text_chunk)

            if chunk_start == -1:
                # Last resort: case-insensitive search
                lower_full = full_content.lower()
                lower_chunk = text_chunk.lower()
                chunk_start = lower_full.find(lower_chunk)
                if chunk_start == -1:
                    # Couldn't locate the chunk in the full content; return the chunk as-is
                    return text_chunk

            # Calculate context boundaries
            # Find the chunk in the full content
            chunk_start = full_content.find(text_chunk)
            if chunk_start == -1:
                return text_chunk

            # Calculate context boundaries
            start = max(0, chunk_start - context_window)
            end = min(len(full_content), chunk_start + len(text_chunk) + context_window)

            # Extract context
            context = full_content[start:end]

            # Add ellipsis if context is truncated
            if start > 0:
                context = f"...{context}"
            if end < len(full_content):
                context = f"{context}..."

            return context

        except Exception as e:
            logger.error(f"Error extracting context: {e}")
            return text_chunk

    def search_with_llm(
        self,
        query: str,
        max_results: int = 5,
        score_threshold: float = 100.0
    ) -> Dict:
        """
        Search for relevant content and generate an LLM-synthesized answer

        Args:
            query (str): Search query
            max_results (int): Maximum number of results to use for context
            score_threshold (float): Maximum distance threshold for relevant results

        Returns:
            Dict: Dictionary containing 'answer', 'sources' (page numbers), and 'confidence'
        """
        if not self.is_initialized:
            raise RuntimeError("Search engine not initialized. Call initialize() first.")

        if not self.use_llm or not self.llm_generator:
            raise RuntimeError("LLM is not available. Use search() method instead.")

        try:
            # Perform embedding search
            search_results = self.search(query, max_results=max_results, score_threshold=score_threshold)

            if not search_results:
                return {
                    "answer": "I couldn't find any relevant information in the Florida Masonic Law Digest to answer your question.",
                    "sources": [],
                    "confidence": 0.0
                }

            # Prepare context for LLM
            context_parts = []
            page_numbers = []

            for result in search_results:
                page_num = result['page_number']
                context = result['context']
                page_numbers.append(page_num)
                context_parts.append(f"[Page {page_num}]\n{context}")

            # Generate LLM response using search_results
            response_dict = self.llm_generator.generate_response(
                query=query,
                search_results=search_results,
                max_tokens=1000,
                temperature=0.3
            )

            # Extract the answer from the response
            llm_response = response_dict.get('answer', response_dict.get('response', ''))

            # Calculate confidence based on relevance scores
            avg_score = sum(r['relevance_score'] for r in search_results) / len(search_results)
            # Convert distance score to confidence (lower distance = higher confidence)
            # Normalize to 0-1 range (assuming max useful distance is around 1.0)
            confidence = max(0.0, min(1.0, 1.0 - (avg_score / 1.0)))

            return {
                "answer": llm_response,
                "sources": page_numbers,
                "confidence": confidence
            }

        except Exception as e:
            logger.error(f"Error during LLM search: {e}")
            raise

    def get_page_content(self, page_number: int) -> Optional[str]:
        """
        Get the full content of a specific page

        Args:
            page_number (int): The page number to retrieve

        Returns:
            Optional[str]: The page content if found, None otherwise
        """
        if not self.is_initialized:
            raise RuntimeError("Search engine not initialized. Call initialize() first.")

        return self.data_loader.get_page_content(page_number)

def main():
    """Main function to test the search engine"""
    try:
        # Initialize search engine
        search_engine = SearchEngine()
        search_engine.initialize()

        # Test searches
        test_queries = [
            "What are the requirements for becoming a Master Mason?",
            "How are lodge officers elected?",
            "What are the duties of the Worshipful Master?"
        ]

        for query in test_queries:
            logger.info(f"\nSearching for: '{query}'")
            results = search_engine.search(query, max_results=2)

            for i, result in enumerate(results, 1):
                logger.info(f"\nResult {i}:")
                logger.info(f"Page: {result['page_number']}")
                logger.info(f"Score: {result['relevance_score']:.4f}")
                logger.info(f"Context: {result['context'][:200]}...")

    except Exception as e:
        logger.error(f"Error in main: {e}")
        raise

if __name__ == "__main__":
    main()