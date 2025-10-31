"""
Command-line interface for the Florida Masonic Law Digital Assistant
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from src.search import SearchEngine

from src.search import SearchEngine

def main():
    print("=" * 80)
    print("Florida Masonic Law Digital Assistant")
    print("=" * 80)
    print("\nInitializing search engine with LLM integration...")

    import os

    base_path = Path(__file__).parent
    data_path = base_path / "data" / "processing_metadata.json"
    index_path = base_path / "data" / "faiss_index"
    embeddings_path = base_path / "data" / "embeddings.pkl"

    # Get LLM provider from environment or use default
    llm_provider = os.getenv("LLM_PROVIDER", "groq")
    llm_model = os.getenv("LLM_MODEL", None)

    search_engine = SearchEngine(
        data_path=str(data_path),
        model_name="all-MiniLM-L6-v2",
        index_path=str(index_path),
        embeddings_path=str(embeddings_path),
        use_llm=True,
        llm_provider=llm_provider,
        llm_model=llm_model
    )

    search_engine.initialize()

    if search_engine.use_llm:
        print("✓ Search engine initialized with LLM support!\n")
    else:
        print("✓ Search engine initialized (LLM not available - using raw search)\n")

    print("You can now ask questions about Florida Masonic Law.")
    print("The AI will analyze the relevant sections and provide a synthesized answer.")
    print("Type 'quit' or 'exit' to end the session.\n")

    while True:
        try:
            query = input("\nYour question: ").strip()

            if query.lower() in ['quit', 'exit', 'q']:
                print("\nThank you for using the Florida Masonic Law Digital Assistant!")
                break

            if not query:
                continue

            print("\nSearching and analyzing...")

            if search_engine.use_llm:
                response = search_engine.search_with_llm(query, max_results=5)

                print("\n" + "=" * 80)
                print("ANSWER")
                print("=" * 80)
                print(response['answer'])

                print("\n" + "=" * 80)
                print(f"SOURCES: Pages {', '.join(map(str, response['sources']))}")
                print(f"CONFIDENCE: {response['confidence']:.2%}")
                print("=" * 80)
            else:
                results = search_engine.search(query, max_results=3)

                if not results:
                    print("No relevant information found for your query.")
                    continue

                print("\n" + "=" * 80)
                print("RESULTS")
                print("=" * 80)

                for i, result in enumerate(results, 1):
                    page_num = result['page_number']
                    score = result['relevance_score']
                    context = result['context']

                    print(f"\n[Result {i}] Page {page_num} (Relevance: {score:.4f})")
                    print("-" * 80)
                    print(context)

                print("\n" + "=" * 80)

        except KeyboardInterrupt:
            print("\n\nThank you for using the Florida Masonic Law Digital Assistant!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            continue

if __name__ == "__main__":
    main()
