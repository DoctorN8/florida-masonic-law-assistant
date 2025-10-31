"""
LLM Response Generator for Florida Masonic Law Assistant
Supports multiple LLM providers: Groq (fast API), Ollama (local)
"""

import os
import logging
from typing import List, Dict, Optional
from pathlib import Path

try:
    from groq import Groq
except ImportError:
    Groq = None

try:
    import ollama
except ImportError:
    ollama = None

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class LLMResponseGenerator:
    """Generates coherent responses using LLM based on RAG search results"""

    SUPPORTED_PROVIDERS = {
        "groq": {
            "name": "Groq",
            "default_model": "llama-3.3-70b-versatile",
            "description": "Fast API-based (free tier available)",
            "requires_api_key": True
        },
        "ollama": {
            "name": "Ollama",
            "default_model": "llama3.2",
            "description": "Local inference (100% free)",
            "requires_api_key": False
        }
    }

    def __init__(
        self,
        provider: str = "groq",
        model: Optional[str] = None,
        api_key: Optional[str] = None
    ):
        """
        Initialize the LLM response generator

        Args:
            provider: LLM provider ("groq" or "ollama")
            model: Model name (uses provider default if not specified)
            api_key: API key for provider (if required)

        Raises:
            ValueError: If provider is not supported or required dependencies missing
        """
        self.provider = provider.lower()

        if self.provider not in self.SUPPORTED_PROVIDERS:
            raise ValueError(
                f"Unsupported provider: {provider}. "
                f"Supported: {', '.join(self.SUPPORTED_PROVIDERS.keys())}"
            )

        provider_info = self.SUPPORTED_PROVIDERS[self.provider]
        self.model = model or provider_info["default_model"]

        # Initialize provider-specific client
        if self.provider == "groq":
            self._init_groq(api_key)
        elif self.provider == "ollama":
            self._init_ollama()

        logger.info(
            f"Initialized LLM generator: {provider_info['name']} "
            f"with model {self.model}"
        )

    def _init_groq(self, api_key: Optional[str]):
        """Initialize Groq client"""
        if Groq is None:
            raise ImportError(
                "groq package not installed. Run: pip install groq"
            )

        self.api_key = api_key or os.getenv("GROQ_API_KEY")

        if not self.api_key:
            raise ValueError(
                "Groq API key not found. Set GROQ_API_KEY environment variable "
                "or pass api_key parameter. Get free key at: https://console.groq.com"
            )

        self.client = Groq(api_key=self.api_key)
        logger.info("Groq client initialized")

    def _init_ollama(self):
        """Initialize Ollama client"""
        if ollama is None:
            raise ImportError(
                "ollama package not installed. Run: pip install ollama"
            )

        # Test if Ollama is running
        try:
            ollama.list()
            logger.info("Ollama is running")
        except Exception as e:
            raise RuntimeError(
                f"Ollama is not running or not accessible: {e}\n"
                "Start Ollama with: ollama serve"
            )

        # Check if model is available
        try:
            models = ollama.list()
            model_names = [m['name'] for m in models.get('models', [])]

            if not any(self.model in name for name in model_names):
                logger.warning(
                    f"Model {self.model} not found. Pulling it now..."
                )
                ollama.pull(self.model)
                logger.info(f"Successfully pulled {self.model}")
        except Exception as e:
            logger.warning(f"Could not verify model availability: {e}")

    def generate_response(
        self,
        query: str,
        search_results: List[Dict],
        max_tokens: int = 1000,
        temperature: float = 0.3
    ) -> Dict[str, any]:
        """
        Generate a coherent response based on search results

        Args:
            query: User's question
            search_results: List of search results from RAG
            max_tokens: Maximum tokens for response
            temperature: Sampling temperature (0.0-1.0, lower = more focused)

        Returns:
            Dict containing:
                - answer: Generated answer
                - sources: List of page numbers cited
                - confidence: Confidence score
        """
        try:
            if not search_results:
                return {
                    "answer": "I couldn't find relevant information in the Florida Masonic Law digest to answer your question.",
                    "sources": [],
                    "confidence": 0.0
                }

            context = self._format_context(search_results)
            system_prompt = self._get_system_prompt()
            user_prompt = self._get_user_prompt(query, context)

            # Generate response based on provider
            if self.provider == "groq":
                answer = self._generate_groq(system_prompt, user_prompt, max_tokens, temperature)
            elif self.provider == "ollama":
                answer = self._generate_ollama(system_prompt, user_prompt, max_tokens, temperature)
            else:
                raise ValueError(f"Unknown provider: {self.provider}")

            sources = [result['page_number'] for result in search_results]

            # Calculate confidence based on relevance scores
            avg_relevance = sum(r['relevance_score'] for r in search_results) / len(search_results)
            confidence = 1.0 - min(avg_relevance / 100.0, 1.0)

            logger.info(f"Generated response with {len(sources)} sources cited")

            return {
                "answer": answer,
                "sources": sources,
                "confidence": confidence
            }

        except Exception as e:
            logger.error(f"Error generating LLM response: {e}")
            return {
                "answer": f"Error generating response: {str(e)}",
                "sources": [],
                "confidence": 0.0
            }

    def _generate_groq(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int,
        temperature: float
    ) -> str:
        """Generate response using Groq API"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=max_tokens,
            temperature=temperature
        )
        return response.choices[0].message.content

    def _generate_ollama(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int,
        temperature: float
    ) -> str:
        """Generate response using Ollama"""
        response = ollama.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            options={
                "num_predict": max_tokens,
                "temperature": temperature
            }
        )
        return response['message']['content']

    def _get_system_prompt(self) -> str:
        """Get the system prompt for the LLM"""
        return """You are an expert assistant for the Florida Masonic Law Digest.
Your role is to provide accurate, well-cited answers based on the provided context from the digest.

Guidelines:
1. Answer questions accurately based ONLY on the provided context
2. Cite specific page numbers when referencing information
3. If the context doesn't contain enough information, say so clearly
4. Be concise but thorough
5. Use formal, professional language appropriate for legal/fraternal documents
6. When citing, use format: (Page X) or (Pages X, Y, Z)
7. Do not make up information or use knowledge outside the provided context"""

    def _get_user_prompt(self, query: str, context: str) -> str:
        """Get the user prompt with query and context"""
        return f"""Question: {query}

Context from Florida Masonic Law Digest:
{context}

Please provide a comprehensive answer to the question based on the context above.
Include specific page citations for all information referenced."""

    def _format_context(self, search_results: List[Dict]) -> str:
        """Format search results into context for LLM"""
        context_parts = []

        for i, result in enumerate(search_results, 1):
            page = result['page_number']
            content = result['context']
            score = result['relevance_score']

            context_parts.append(
                f"[Source {i} - Page {page} - Relevance: {score:.4f}]\n{content}\n"
            )

        return "\n".join(context_parts)


def list_available_providers():
    """List all available LLM providers and their status"""
    print("Available LLM Providers:")
    print("=" * 80)

    for provider_id, info in LLMResponseGenerator.SUPPORTED_PROVIDERS.items():
        status = "✓" if _check_provider_available(provider_id) else "✗"
        print(f"\n{status} {info['name']} ({provider_id})")
        print(f"   Model: {info['default_model']}")
        print(f"   Description: {info['description']}")
        print(f"   API Key Required: {info['requires_api_key']}")


def _check_provider_available(provider: str) -> bool:
    """Check if a provider is available"""
    if provider == "groq":
        return Groq is not None and os.getenv("GROQ_API_KEY") is not None
    elif provider == "ollama":
        if ollama is None:
            return False
        try:
            ollama.list()
            return True
        except:
            return False
    return False


if __name__ == "__main__":
    print("Testing LLM Response Generator...")
    print()

    list_available_providers()

    print("\n" + "=" * 80)
    print("Testing Response Generation")
    print("=" * 80)

    test_results = [
        {
            'page_number': 289,
            'relevance_score': 0.5937,
            'context': 'A committee of three Brethren of knowledge, dedication, and tact, of which at least one shall be a Past Master and Chairman appointed by the Worshipful Master, who shall be responsible for reporting to the Master on the Candidate.'
        },
        {
            'page_number': 171,
            'relevance_score': 0.5977,
            'context': 'The Senior Grand Warden, the Junior Grand Warden, the Grand Treasurer, and two members appointed by the Grand Master, one of which shall be a Past Grand Master.'
        }
    ]

    # Try Groq first, fallback to Ollama
    try:
        print("\nTrying Groq...")
        generator = LLMResponseGenerator(provider="groq")
        response = generator.generate_response(
            "What are the requirements for becoming a Master Mason?",
            test_results
        )

        print("\nGenerated Response:")
        print("=" * 80)
        print(response['answer'])
        print("\nSources:", response['sources'])
        print("Confidence:", f"{response['confidence']:.2%}")

    except Exception as e:
        print(f"Groq failed: {e}")

        try:
            print("\nTrying Ollama...")
            generator = LLMResponseGenerator(provider="ollama")
            response = generator.generate_response(
                "What are the requirements for becoming a Master Mason?",
                test_results
            )

            print("\nGenerated Response:")
            print("=" * 80)
            print(response['answer'])
            print("\nSources:", response['sources'])
            print("Confidence:", f"{response['confidence']:.2%}")

        except Exception as e2:
            print(f"Ollama failed: {e2}")
            print("\nPlease configure at least one provider:")
            print("- Groq: Set GROQ_API_KEY (get free key at https://console.groq.com)")
            print("- Ollama: Run 'ollama serve' and 'ollama pull llama3.2'")
