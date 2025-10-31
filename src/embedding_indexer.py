# embedding_indexer.py - Auto-generated module
"""
Embedding and indexing module for the Florida Masonic Law Digital Assistant
Handles text embedding generation and FAISS index management
"""

import logging
from pathlib import Path
from typing import List, Tuple, Optional
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import pickle

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class EmbeddingIndexer:
    """Handles text embedding generation and similarity search using FAISS"""

    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2",
        index_path: str = "data/faiss_index",
        embeddings_path: str = "data/embeddings.pkl"
    ):
        """
        Initialize the EmbeddingIndexer

        Args:
            model_name (str): Name of the sentence-transformer model to use
            index_path (str): Path to save/load the FAISS index
            embeddings_path (str): Path to save/load the embeddings data
        """
        self.model_name = model_name
        self.index_path = Path(index_path)
        self.embeddings_path = Path(embeddings_path)

        # Initialize the embedding model
        try:
            self.model = SentenceTransformer(model_name)
            self.embedding_dim = self.model.get_sentence_embedding_dimension()
            logger.info(f"Initialized embedding model: {model_name}")
        except Exception as e:
            logger.error(f"Error loading embedding model: {e}")
            raise

        # Initialize FAISS index
        self.index = None
        self.text_chunks: List[str] = []
        self.page_numbers: List[int] = []

    def create_embeddings(self, chunks: List[Tuple[str, int]]) -> None:
        """
        Create embeddings for text chunks and build the FAISS index

        Args:
            chunks (List[Tuple[str, int]]): List of (text_chunk, page_number) tuples
        """
        try:
            if not chunks:
                raise ValueError("No text chunks provided")

            # Separate chunks and page numbers
            self.text_chunks = [chunk[0] for chunk in chunks]
            self.page_numbers = [chunk[1] for chunk in chunks]

            # Generate embeddings
            logger.info("Generating embeddings...")
            embeddings = self.model.encode(
                self.text_chunks,
                show_progress_bar=True,
                convert_to_numpy=True
            )

            # Initialize and build FAISS index
            self.index = faiss.IndexFlatL2(self.embedding_dim)
            self.index.add(embeddings.astype(np.float32))

            # Save index and embeddings data
            self._save_index_and_data()

            logger.info(f"Created and saved index with {len(chunks)} embeddings")

        except Exception as e:
            logger.error(f"Error creating embeddings: {e}")
            raise

    def load_index(self) -> bool:
        """
        Load existing FAISS index and embeddings data from disk

        Returns:
            bool: True if loading successful, False otherwise
        """
        try:
            if not (self.index_path.exists() and self.embeddings_path.exists()):
                logger.warning("No existing index found")
                return False

            # Load FAISS index
            self.index = faiss.read_index(str(self.index_path))

            # Load embeddings data
            with open(self.embeddings_path, 'rb') as f:
                data = pickle.load(f)
                self.text_chunks = data['text_chunks']
                self.page_numbers = data['page_numbers']

            logger.info(f"Loaded index with {len(self.text_chunks)} embeddings")
            return True

        except Exception as e:
            logger.error(f"Error loading index: {e}")
            return False

    def _save_index_and_data(self) -> None:
        """Save FAISS index and embeddings data to disk"""
        try:
            # Create directory if it doesn't exist
            self.index_path.parent.mkdir(parents=True, exist_ok=True)

            # Save FAISS index
            faiss.write_index(self.index, str(self.index_path))

            # Save embeddings data
            data = {
                'text_chunks': self.text_chunks,
                'page_numbers': self.page_numbers
            }
            with open(self.embeddings_path, 'wb') as f:
                pickle.dump(data, f)

            logger.info("Saved index and embeddings data to disk")

        except Exception as e:
            logger.error(f"Error saving index and data: {e}")
            raise

    def search(
        self,
        query: str,
        k: int = 5
    ) -> List[Tuple[str, int, float]]:
        """
        Search for similar text chunks using the query

        Args:
            query (str): Search query
            k (int): Number of results to return

        Returns:
            List[Tuple[str, int, float]]: List of (text_chunk, page_number, similarity_score) tuples
        """
        try:
            if not self.index:
                raise ValueError("Index not initialized. Create or load an index first.")

            # Generate query embedding
            query_embedding = self.model.encode([query])

            # Search the index
            distances, indices = self.index.search(
                query_embedding.astype(np.float32),
                k
            )

            # Prepare results
            results = []
            for idx, (distance, index) in enumerate(zip(distances[0], indices[0])):
                if index < len(self.text_chunks):
                    results.append((
                        self.text_chunks[index],
                        self.page_numbers[index],
                        float(distance)  # Convert to float for better serialization
                    ))

            return results

        except Exception as e:
            logger.error(f"Error during search: {e}")
            raise

def main():
    """Main function to test the embedding indexer"""
    try:
        # Create sample data
        sample_chunks = [
            ("This is a test chunk about Masonic Law.", 1),
            ("Another test chunk about regulations.", 2),
            ("Third test chunk about procedures.", 3)
        ]

        # Initialize indexer
        indexer = EmbeddingIndexer()

        # Try loading existing index
        if not indexer.load_index():
            # Create new index if loading fails
            logger.info("Creating new index...")
            indexer.create_embeddings(sample_chunks)

        # Test search
        query = "masonic regulations"
        results = indexer.search(query, k=2)

        logger.info(f"\nSearch results for query: '{query}'")
        for text, page, score in results:
            logger.info(f"Page {page} (Score: {score:.4f}): {text[:100]}...")

    except Exception as e:
        logger.error(f"Error in main: {e}")
        raise

if __name__ == "__main__":
    main()