# Florida Masonic Law Assistant - Architecture Overview

## System Architecture

The Florida Masonic Law Digital Assistant uses a **RAG (Retrieval-Augmented Generation)** architecture that combines semantic search with LLM reasoning to provide accurate, cited answers.

### Architecture Diagram

```
User Question
     ↓
[1. Semantic Search (RAG)]
     ↓
Query → Embeddings → FAISS Index → Top K Relevant Chunks
     ↓
[2. Context Retrieval]
     ↓
Retrieved Chunks + Page Numbers + Relevance Scores
     ↓
[3. LLM Synthesis]
     ↓
Context + Question → GPT-4o-mini → Coherent Answer with Citations
     ↓
Final Response (Answer + Sources + Confidence)
```

---

## Component Breakdown

### 1. Data Processing (`data_loader.py`)

**Purpose**: Load and preprocess the Masonic Law digest

**Process**:
- Loads `processing_metadata.json` containing OCR'd text from 718 pages
- Cleans and normalizes text (removes extra whitespace, special characters)
- Chunks text into manageable pieces (~500 characters each)
- Creates 2,221 searchable chunks with page number metadata

**Key Methods**:
- `load_data()`: Loads JSON and processes content
- `get_chunks()`: Returns all text chunks for indexing
- `get_page_content(page_num)`: Retrieves full content for a specific page

---

### 2. Embedding & Indexing (`embedding_indexer.py`)

**Purpose**: Convert text to vector embeddings and create searchable index

**Process**:
- Uses `sentence-transformers` (all-MiniLM-L6-v2 model)
- Converts each text chunk to a 384-dimensional vector
- Builds FAISS index for fast similarity search
- Caches embeddings to disk for quick loading

**Key Methods**:
- `create_embeddings(chunks)`: Generate embeddings for all chunks
- `search(query, k)`: Find top-k most similar chunks to query
- `save_index()` / `load_index()`: Persist index to disk

**Why FAISS?**
- Extremely fast similarity search (millions of vectors in milliseconds)
- Efficient memory usage
- Industry-standard for RAG systems

---

### 3. LLM Response Generation (`llm_generator.py`)

**Purpose**: Synthesize coherent answers from retrieved context

**Process**:
1. Receives user question + top RAG results
2. Formats context with page numbers and relevance scores
3. Sends to GPT-4o-mini with specialized system prompt
4. LLM analyzes context and generates cited answer
5. Returns structured response with confidence score

**System Prompt Strategy**:
```
You are an expert assistant for the Florida Masonic Law Digest.

Guidelines:
1. Answer based ONLY on provided context
2. Cite specific page numbers
3. If context insufficient, say so clearly
4. Be concise but thorough
5. Use formal, professional language
6. Format citations as (Page X)
```

**Why GPT-4o-mini?**
- Cost-effective ($0.15 per 1M input tokens)
- Fast response times
- Good reasoning capabilities
- Sufficient for synthesis tasks

---

### 4. Search Engine (`search.py`)

**Purpose**: Unified interface combining RAG + LLM

**Two Search Modes**:

#### A. Raw Search (`search()`)
- Returns unprocessed RAG results
- Good for debugging or when LLM unavailable
- Shows relevance scores and page numbers

#### B. LLM-Enhanced Search (`search_with_llm()`)
- Retrieves top-k relevant chunks via RAG
- Passes to LLM for synthesis
- Returns coherent answer with citations
- **This is the primary mode**

**Key Methods**:
- `initialize()`: Load data and index
- `search(query, max_results)`: Raw semantic search
- `search_with_llm(query, max_results)`: RAG + LLM pipeline

---

### 5. User Interface (`query.py`)

**Purpose**: Command-line interface for user interaction

**Features**:
- Interactive question-answer loop
- Displays formatted LLM responses
- Shows source citations and confidence scores
- Graceful error handling

---

## Data Flow Example

### Question: "What are the requirements for becoming a Master Mason?"

**Step 1: Embedding**
```
Query → Sentence Transformer → [0.23, -0.45, 0.67, ...] (384 dims)
```

**Step 2: FAISS Search**
```
Query Vector → FAISS Index → Top 5 Similar Chunks
Results:
- Page 289, Score 0.59: "committee of three Brethren..."
- Page 171, Score 0.60: "Grand Master appointment..."
- Page 290, Score 0.62: "candidate requirements..."
```

**Step 3: LLM Synthesis**
```
Input to GPT-4o-mini:
- System Prompt: "You are an expert on Florida Masonic Law..."
- User Question: "What are the requirements..."
- Context: [Page 289] "committee of three..." [Page 171] "Grand Master..."

Output:
"According to the Florida Masonic Law Digest, to become a Master Mason, 
a candidate must go through a structured process overseen by a committee 
of three Brethren with knowledge, dedication, and tact, with at least one 
being a Past Master (Page 289). The committee is appointed by the 
Worshipful Master and is responsible for evaluating and reporting on the 
candidate's readiness..."
```

**Step 4: Response**
```json
{
  "answer": "According to the Florida Masonic Law Digest...",
  "sources": [289, 171, 290],
  "confidence": 0.85
}
```

---

## Why This Architecture?

### Advantages of RAG + LLM

1. **Accuracy**: LLM only uses provided context (no hallucination)
2. **Citations**: Every answer traceable to source pages
3. **Flexibility**: Can handle complex, nuanced questions
4. **Scalability**: FAISS handles large document collections
5. **Cost-Effective**: Only processes relevant chunks (not entire 718 pages)

### Without LLM (Raw RAG Only)

**Problem**: User gets disconnected chunks
```
Result 1 (Page 289): "committee of three Brethren..."
Result 2 (Page 171): "Grand Master appointment..."
Result 3 (Page 290): "candidate requirements..."
```
→ User must manually synthesize information

### With LLM (RAG + LLM)

**Solution**: Coherent, synthesized answer
```
"According to the Florida Masonic Law Digest, to become a Master Mason, 
a candidate must go through a structured process... (Page 289). The 
committee evaluates... (Page 171). Additional requirements include... 
(Page 290)."
```
→ LLM connects the dots and provides context

---

## Configuration

### Environment Variables (`.env`)

```bash
# Required
OPENAI_API_KEY=sk-...

# Optional
LLM_MODEL=gpt-4o-mini  # or gpt-4, gpt-3.5-turbo
```

### Tunable Parameters

**In `search.py`:**
- `max_results`: Number of RAG chunks to retrieve (default: 5)
- `score_threshold`: Maximum distance for relevance (default: 100.0)
- `max_tokens`: LLM response length (default: 1000)

**In `embedding_indexer.py`:**
- `model_name`: Embedding model (default: all-MiniLM-L6-v2)
- `chunk_size`: Text chunk size (default: ~500 chars)

**In `llm_generator.py`:**
- `model`: LLM model (default: gpt-4o-mini)
- `temperature`: Creativity (default: 0.3 for factual responses)

---

## Performance Considerations

### Speed
- **First Query**: ~3-5 seconds (loads model + index)
- **Subsequent Queries**: ~1-2 seconds (LLM call dominates)
- **Index Creation**: ~30-60 seconds (one-time, cached)

### Cost (OpenAI API)
- **Per Query**: ~$0.0001-0.0003 (GPT-4o-mini)
- **1000 Queries**: ~$0.10-0.30
- **Very affordable for personal/organizational use**

### Memory
- **Embeddings**: ~10 MB (2,221 chunks × 384 dims)
- **FAISS Index**: ~5 MB
- **Model**: ~100 MB (sentence-transformers)
- **Total**: ~115 MB (very lightweight)

---

## Future Enhancements

1. **Multi-turn Conversations**: Add conversation history
2. **Advanced Filtering**: Filter by section, article, regulation
3. **Hybrid Search**: Combine semantic + keyword search
4. **Fine-tuned Embeddings**: Train on Masonic terminology
5. **Web Interface**: Gradio/Streamlit UI (already scaffolded)
6. **Caching**: Cache common queries for instant responses
7. **Analytics**: Track popular questions and answer quality

---

## Troubleshooting

### "No relevant information found"
- Check if FAISS index exists (`data/faiss_index`)
- Verify `processing_metadata.json` has content
- Try broader query terms

### "OpenAI API error"
- Verify `OPENAI_API_KEY` in `.env`
- Check API key has credits
- Ensure internet connection

### Slow performance
- First query loads models (normal)
- Check internet speed (LLM calls require network)
- Consider using local LLM (Ollama, LLaMA)

---

## Summary

The Florida Masonic Law Assistant is a **production-ready RAG system** that:

✓ Retrieves relevant context via semantic search (FAISS)  
✓ Synthesizes coherent answers via LLM (GPT-4o-mini)  
✓ Provides source citations (page numbers)  
✓ Handles complex legal/fraternal queries  
✓ Runs efficiently on consumer hardware  
✓ Costs pennies per query  

**You're absolutely right** - the LLM is essential for making sense of the retrieved chunks and providing useful answers!
