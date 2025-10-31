# 🏛️ Florida Masonic Law Digital Assistant

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Gradio](https://img.shields.io/badge/Gradio-4.0+-orange.svg)](https://gradio.app/)

A powerful AI-powered digital assistant for querying and understanding the **Digest of Masonic Law of Florida**. This project leverages modern NLP techniques, RAG (Retrieval-Augmented Generation), and LLM integration to provide accurate, source-cited answers to questions about Masonic regulations and protocols.

🌐 **[Try Live Demo](#)** | 📖 **[Documentation](QUICKSTART.md)** | 🚀 **[Deploy Guide](DEPLOYMENT.md)**

---

## ✨ Features

- 🤖 **LLM-Enhanced Responses**: Uses Groq (fast) or Ollama (local) to synthesize coherent answers
- 🔍 **RAG (Retrieval-Augmented Generation)**: Combines semantic search with LLM reasoning
- 🌐 **Web Interface**: Beautiful Gradio UI for easy interaction
- 💻 **CLI Interface**: Command-line tool for quick queries
- 📚 **Source Citations**: All answers include specific page references
- ⚡ **Fast Semantic Search**: FAISS-powered vector search
- 🔧 **Multiple LLM Providers**: Choose between Groq (API) or Ollama (local)
- 🐳 **Docker Ready**: Easy containerized deployment
- ☁️ **Cloud Deploy**: One-click deploy to Hugging Face, Render, Railway

---

## LLM Provider Options

### Groq (Recommended) ⚡
- **Speed**: 300+ tokens/second (extremely fast)
- **Cost**: Free tier (generous limits)
- **Quality**: Llama 3.1 70B (excellent)
- **Setup**: Just get API key from https://console.groq.com

### Ollama (Local Alternative) 🏠
- **Speed**: 20-30 tokens/second
- **Cost**: 100% free
- **Quality**: Llama 3.2 8B (good)
- **Setup**: Install Ollama locally

**See [LLM_COMPARISON.md](LLM_COMPARISON.md) for detailed comparison**

---

## How It Works

1. **Semantic Search (RAG)**: Your question is converted to embeddings and matched against the indexed Masonic Law digest
2. **Context Retrieval**: The most relevant sections are retrieved with page numbers
3. **LLM Synthesis**: An LLM (Groq/Ollama) analyzes the retrieved context and generates a coherent, cited answer
4. **Source Attribution**: All answers include specific page references from the digest

---

## Project Structure

```
project-root/
│
├── data/
│   ├── processing_metadata.json      # Preprocessed Masonic Law text (JSON)
│   ├── faiss_index                   # FAISS vector index
│   └── embeddings.pkl                # Cached embeddings
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py               # Loads and preprocesses text data
│   ├── embedding_indexer.py         # Embedding and FAISS index logic
│   ├── search.py                    # Unified search interface
│   ├── llm_generator.py             # LLM response generation (Groq/Ollama)
│   └── main.py                      # Gradio web interface (optional)
│
├── query.py                         # Command-line interface
├── test_setup.py                    # Setup verification script
├── requirements.txt
├── .env.example                     # Environment variables template
├── README.md
├── LLM_COMPARISON.md                # Detailed LLM provider comparison
└── ARCHITECTURE.md                  # System architecture documentation
```

---

## 🚀 Quick Start

### Web Interface (Recommended)

```bash
# 1. Clone repository
git clone https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git
cd florida-masonic-law-assistant

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure API key
cp .env.example .env
# Edit .env and add: GROQ_API_KEY=your_key_here

# 4. Launch web interface
python start_web.py

# 5. Open browser to http://localhost:7860
```

### Command Line Interface

```bash
python query.py
```

**📖 See [QUICKSTART.md](QUICKSTART.md) for detailed instructions**

---

## 🎯 Example Queries

Try asking:
- "What are the requirements for becoming a Master Mason?"
- "Who can drink alcohol in the Lodge building?"
- "What are the duties of the Grand Master?"
- "How are lodge officers elected?"

---

## 🏗️ Architecture

```
┌─────────────┐
│   User      │
│   Query     │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────┐
│  Embedding Model                │
│  (sentence-transformers)        │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│  FAISS Vector Search            │
│  (semantic similarity)          │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│  Context Retrieval              │
│  (top-k relevant passages)      │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│  LLM Synthesis                  │
│  (Groq/Ollama)                  │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│  Answer + Page Citations        │
└─────────────────────────────────┘

---

## 📦 Deployment Options

### 🌐 Hugging Face Spaces (Easiest)
```bash
# One-click deploy to HF Spaces
# See GITHUB_DEPLOYMENT.md for instructions
```
[![Deploy to Hugging Face](https://img.shields.io/badge/Deploy-Hugging%20Face-yellow)](https://huggingface.co/spaces)

### 🚂 Railway
```bash
# Deploy to Railway with one click
```
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app)

### 🐳 Docker
```bash
docker-compose up -d
```

### ☁️ Cloud Platforms
- Google Cloud Run
- AWS ECS
- Azure Container Instances

**📖 See [DEPLOYMENT.md](DEPLOYMENT.md) for all deployment options**
**📖 See [GITHUB_DEPLOYMENT.md](GITHUB_DEPLOYMENT.md) for GitHub-specific deployment**

---

## 📁 Project Structure

```
florida-masonic-law-assistant/
├── app.py                      # Hugging Face Spaces entry point
├── start_web.py                # Web interface launcher
├── query.py                    # CLI interface
├── test_setup.py               # Setup verification
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker configuration
├── docker-compose.yml          # Docker Compose config
├── .env.example                # Environment template
├── .gitignore                  # Git ignore rules
│
├── src/
│   ├── __init__.py
│   ├── main.py                 # Gradio web interface
│   ├── search.py               # Search engine
│   ├── llm_generator.py        # LLM integration
│   ├── embedding_indexer.py    # Vector embeddings
│   └── data_loader.py          # Data processing
│
├── data/
│   ├── processing_metadata.json
│   ├── faiss_index
│   └── embeddings.pkl
│
└── docs/
    ├── README.md               # This file
    ├── QUICKSTART.md           # Quick start guide
    ├── DEPLOYMENT.md           # Deployment guide
    ├── GITHUB_DEPLOYMENT.md    # GitHub deployment
    ├── ARCHITECTURE.md         # System architecture
    └── LLM_COMPARISON.md       # LLM provider comparison
```

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file:

```bash
# LLM Provider (groq or ollama)
LLM_PROVIDER=groq

# Groq Configuration
GROQ_API_KEY=your_groq_api_key_here
LLM_MODEL=llama-3.3-70b-versatile

# Ollama Configuration (alternative)
# LLM_PROVIDER=ollama
# LLM_MODEL=llama3.2
```

### LLM Provider Options

| Provider | Speed | Cost | Quality | Setup |
|----------|-------|------|---------|-------|
| **Groq** ⚡ | 300+ tok/s | Free tier | Excellent | API key |
| **Ollama** 🏠 | 20-30 tok/s | 100% Free | Good | Local install |

**📖 See [LLM_COMPARISON.md](LLM_COMPARISON.md) for detailed comparison**

---

## 🧪 Testing

```bash
# Verify setup
python test_setup.py

# Run CLI
python query.py

# Launch web interface
python start_web.py
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Sentence Transformers** for embedding models
- **FAISS** for efficient vector search
- **Groq** for fast LLM inference
- **Gradio** for the web interface
- **Florida Grand Lodge** for the Masonic Law Digest

---

## 📞 Support

- 📖 [Documentation](QUICKSTART.md)
- 🐛 [Report Issues](https://github.com/YOUR_USERNAME/florida-masonic-law-assistant/issues)
- 💬 [Discussions](https://github.com/YOUR_USERNAME/florida-masonic-law-assistant/discussions)

---

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

---

**Made with ❤️ for the Masonic Community**
```

**📖 See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed system design**

---

## Detailed Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd <your-repo-directory>
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure LLM Provider

**Using Groq (Recommended)**:
Create a `.env` file in the project root:
```bash
cp .env.example .env
```

Edit `.env` and add your Groq API key:
```
GROQ_API_KEY=your_actual_api_key_here
LLM_PROVIDER=groq
```

Get your API key from: https://console.groq.com

**Using Ollama (Local)**:
1. Install Ollama from: https://ollama.com/download
2. Pull the model:
   ```bash
   ollama pull llama3.2
   ```
3. Start Ollama server:
   ```bash
   ollama serve
   ```
4. Configure `.env`:
   ```
   LLM_PROVIDER=ollama
   OLLAMA_MODEL=llama3.2
   ```

### 4. Prepare your data

Place your `processing_metadata.json` (containing the extracted text from the Digest) in the `data/` directory. The first run will create the FAISS index and embeddings (this may take a few minutes).

### 5. Verify Setup

```bash
python test_setup.py
```

This will check that all dependencies are installed and configured correctly.

### 6. Run the application

**Command-line interface (Recommended)**:
```bash
python query.py
```

**Test individual components**:
```bash
# Test LLM generator
python src/llm_generator.py

# Test search engine
python src/search.py
```

---

## Usage

### Command-Line Interface

Run the interactive query interface:
```bash
python query.py
```

Example interaction:
```
Your question: What are the requirements for becoming a Master Mason?

Searching and analyzing...

================================================================================
ANSWER
================================================================================
According to the Florida Masonic Law Digest, to become a Master Mason, a
candidate must go through a structured process overseen by a committee.
Specifically, a committee of three Brethren with knowledge, dedication, and
tact must be appointed, with at least one being a Past Master who serves as
Chairman. This committee is appointed by the Worshipful Master and is
responsible for reporting to the Master on the Candidate (Page 289).

[Additional requirements and procedures would be detailed here...]

================================================================================
SOURCES: Pages 289, 171, 290
CONFIDENCE: 85%
================================================================================
```

### Features

- **Natural Language Questions**: Ask questions in plain English
- **LLM-Synthesized Answers**: Coherent, well-structured responses
- **Source Citations**: Every answer includes specific page references
- **Confidence Scores**: Know how reliable the answer is based on source relevance

---

## How It Works

1. **Data Loading:**
   The assistant loads preprocessed text from `processing_metadata.json` using `DataLoader`.

2. **Embedding & Indexing:**  
   Text is chunked and embedded using `sentence-transformers`. A FAISS index enables fast similarity search.

3. **Semantic Search:**  
   User queries are embedded and compared to the indexed chunks. The most relevant passages are returned, with page numbers and context.

---

## Extending the Project

- **UI Integration:**  
  Add a Gradio or Streamlit interface for interactive querying.
- **Document Updates:**  
  Re-run the data loader and indexer if you update the Digest or use a new document.
- **Advanced Features:**  
  Add answer synthesis, multi-page context, or integration with other Masonic resources.

---

## Requirements

See `requirements.txt` for all dependencies.  
Install with:  
```bash
pip install -r requirements.txt
```

---

## Notes

- This project is designed for local development in a Python IDE (VSCode, PyCharm, etc.).
- If you are new to Python projects outside of Kaggle, this structure will help you organize code, data, and dependencies for maintainability and collaboration.

---

## License

[MIT License](LICENSE) (or specify your own)

---

## Acknowledgments

- [Sentence Transformers](https://www.sbert.net/)
- [FAISS](https://github.com/facebookresearch/faiss)
- [Gradio](https://gradio.app/)
- [Streamlit](https://streamlit.io/)

---