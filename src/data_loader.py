# data_loader.py - Auto-generated module
"""
Data loader module for the Florida Masonic Law Digital Assistant
Handles loading and preprocessing of the Masonic Law text data
"""

import json
import logging
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import re

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class DataLoader:
    """Handles loading and preprocessing of Masonic Law text data"""

    def __init__(self, data_path: str = r"C:\Users\theth\OneDrive\Documents\Python Scripts\Florida Masonic Law Assistant\Second Try\data\processing_metadata.json"):
        """
        Initialize the DataLoader

        Args:
            data_path (str): Path to the JSON file containing processed Masonic Law text
        """
        self.data_path = Path(data_path)
        self.raw_content: Dict = {}
        self.processed_content: Dict[int, str] = {}
        self.page_chunks: List[Tuple[str, int]] = []

    def load_data(self) -> None:
        """Load the JSON data file and perform initial validation"""
        try:
            if not self.data_path.exists():
                raise FileNotFoundError(f"Data file not found at {self.data_path}")

            with open(self.data_path, 'r', encoding='utf-8') as file:
                self.raw_content = json.load(file)

            logger.info(f"Successfully loaded data from {self.data_path}")
            self._process_content()

        except json.JSONDecodeError as e:
            logger.error(f"Error decoding JSON file: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error loading data: {e}")
            raise

    def _process_content(self) -> None:
        try:
            if 'ocr_response' in self.raw_content and 'pages' in self.raw_content['ocr_response']:
                pages = self.raw_content['ocr_response']['pages']
                for page_num, content in enumerate(pages, start=1):
                    if isinstance(content, str):
                        cleaned_content = self._clean_text(content)
                        self.processed_content[page_num] = cleaned_content
                    else:
                        logger.warning(f"Skipping non-string content at page {page_num}")
                        continue

            self._create_chunks()
            logger.info("Content processing completed successfully")

        except Exception as e:
            logger.error(f"Error processing content: {e}")
            raise

    def _clean_text(self, text: str) -> str:
        """
        Clean and normalize text content

        Args:
            text (str): Raw text content

        Returns:
            str: Cleaned text content
        """
        if not isinstance(text, str):
            return ""

        # Remove markdown headers
        text = re.sub(r'#{1,6}\s.*?\n', '', text)

        # Remove image tags
        text = re.sub(r'!\[.*?\]\(.*?\)', '', text)

        # Remove multiple newlines
        text = re.sub(r'\n+', '\n', text)

        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)

        # Remove leading/trailing whitespace
        text = text.strip()

        return text

    def _create_chunks(self, chunk_size: int = 1000, overlap: int = 200) -> None:
        """
        Create overlapping chunks of text for better search results

        Args:
            chunk_size (int): Size of each chunk in characters
            overlap (int): Number of characters to overlap between chunks
        """
        self.page_chunks = []

        for page_num, content in self.processed_content.items():
            if not content:
                continue

            # Split content into overlapping chunks
            content_length = len(content)
            start = 0

            while start < content_length:
                end = start + chunk_size
                chunk = content[start:end]

                if chunk:
                    self.page_chunks.append((chunk, page_num))

                start = end - overlap

        logger.info(f"Created {len(self.page_chunks)} text chunks")

    def get_page_content(self, page_number: int) -> Optional[str]:
        """
        Retrieve processed content for a specific page number

        Args:
            page_number (int): The page number to retrieve

        Returns:
            Optional[str]: The processed page content if found, None otherwise
        """
        return self.processed_content.get(page_number)

    def get_chunks(self) -> List[Tuple[str, int]]:
        """
        Get all text chunks with their corresponding page numbers

        Returns:
            List[Tuple[str, int]]: List of (text_chunk, page_number) tuples
        """
        return self.page_chunks

def main():
    """Main function to test the data loader"""
    try:
        loader = DataLoader()
        loader.load_data()

        # Test accessing a specific page
        test_page = 1
        content = loader.get_page_content(test_page)
        if content:
            logger.info(f"Sample content from page {test_page}: {content[:100]}...")
        else:
            logger.warning(f"No content found for page {test_page}")

        # Test chunks
        chunks = loader.get_chunks()
        logger.info(f"Total number of chunks created: {len(chunks)}")
        if chunks:
            logger.info(f"Sample chunk: {chunks[0][0][:100]}... (Page {chunks[0][1]})")

    except Exception as e:
        logger.error(f"Error in main: {e}")
        raise

if __name__ == "__main__":
    main()