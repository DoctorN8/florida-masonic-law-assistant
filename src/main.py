# main.py - Auto-generated module
"""
Florida Masonic Law Digital Assistant
Main script for running the web interface
"""

import gradio as gr
import logging
from pathlib import Path
from typing import Tuple

try:
    from src.search import SearchEngine
except ImportError:
    import sys
    sys.path.append(str(Path(__file__).parent))
    from search import SearchEngine

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class MasonicLawInterface:

    def __init__(self):
        try:
            import os
            from dotenv import load_dotenv

            load_dotenv()

            base_path = Path(__file__).parent.parent
            data_path = base_path / "data" / "processing_metadata.json"
            index_path = base_path / "data" / "faiss_index"
            embeddings_path = base_path / "data" / "embeddings.pkl"

            # Get LLM configuration from environment
            llm_provider = os.getenv("LLM_PROVIDER", "groq")
            llm_model = os.getenv("LLM_MODEL", "llama-3.3-70b-versatile")
            api_key = os.getenv("GROQ_API_KEY")

            self.search_engine = SearchEngine(
                data_path=str(data_path),
                model_name="all-MiniLM-L6-v2",
                index_path=str(index_path),
                embeddings_path=str(embeddings_path),
                use_llm=True,
                llm_provider=llm_provider,
                llm_model=llm_model,
                api_key=api_key
            )
            self.search_engine.initialize()
            logger.info("Interface initialized successfully with LLM support")
        except Exception as e:
            logger.error(f"Error initializing interface: {e}")
            raise

    def process_query(self, query: str) -> Tuple[str, str]:
        try:
            if not query.strip():
                return "Please enter a question.", ""

            # Use LLM-enhanced search
            results = self.search_engine.search_with_llm(query, max_results=5)

            if not results or 'error' in results:
                error_msg = results.get('error', 'No relevant information found')
                return f"Error: {error_msg}", ""

            # Extract LLM response
            answer = results.get('answer', 'No answer generated')
            sources = results.get('sources', [])
            confidence = results.get('confidence', 0.0)

            # Format sources
            if sources:
                sources_text = f"**Sources:** Pages {', '.join(map(str, sources))}\n"
                sources_text += f"**Confidence:** {confidence*100:.1f}%"
            else:
                sources_text = "No sources cited"

            return answer, sources_text

        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return f"An error occurred: {str(e)}", ""
def create_interface() -> gr.Blocks:
    interface = MasonicLawInterface()

    with gr.Blocks(
        title="Florida Masonic Law Digital Assistant",
        theme=gr.themes.Soft()
    ) as demo:
        gr.Markdown("""
        # 🏛️ Florida Masonic Law Digital Assistant

        Ask questions about the **Digest of Masonic Law of Florida**.
        This AI assistant uses advanced semantic search and LLM reasoning to provide accurate,
        source-cited answers from the official digest.
        """)

        with gr.Row():
            with gr.Column(scale=2):
                query_input = gr.Textbox(
                    label="Your Question",
                    placeholder="e.g., What are the requirements for becoming a Master Mason?",
                    lines=3
                )
                submit_btn = gr.Button("🔍 Search", variant="primary", size="lg")

        with gr.Row():
            with gr.Column():
                answer_output = gr.Markdown(label="Answer")
                sources_output = gr.Markdown(label="Sources & Confidence")

        submit_btn.click(
            fn=interface.process_query,
            inputs=[query_input],
            outputs=[answer_output, sources_output]
        )

        query_input.submit(
            fn=interface.process_query,
            inputs=[query_input],
            outputs=[answer_output, sources_output]
        )

        gr.Markdown("### Example Questions")
        gr.Examples(
            examples=[
                ["What are the requirements for becoming a Master Mason?"],
                ["Who can drink alcohol in the Lodge building?"],
                ["How are lodge officers elected?"],
                ["What are the duties of the Worshipful Master?"],
                ["What are the rules for lodge meetings?"],
                ["How can a member be suspended or expelled?"],
                ["What are the requirements for Grand Lodge representation?"]
            ],
            inputs=query_input
        )

        gr.Markdown("""
        ---
        **Note:** All answers are generated from the official Florida Masonic Law Digest
        and include specific page citations for verification.
        """)

    return demo

if __name__ == "__main__":
    demo = create_interface()
    demo.launch(
        share=False,
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True
    )