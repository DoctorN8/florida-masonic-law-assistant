# Setup Guide - Florida Masonic Law Assistant

## Quick Setup (5 Minutes)

### Step 1: Install Dependencies

```bash
pip install groq ollama sentence-transformers faiss-cpu python-dotenv
```

### Step 2: Choose Your LLM Provider

#### Option A: Groq (Recommended - Fast & Free) ⚡

**Why Groq?**
- 300+ tokens/second (extremely fast)
- Free tier with generous limits
- Best quality (Llama 3.1 70B)
- Zero hardware requirements

**Setup**:
1. Go to https://console.groq.com
2. Sign up (takes 30 seconds)
3. Create API key
4. Create `.env` file:
   ```bash
   LLM_PROVIDER=groq
   GROQ_API_KEY=your_key_here
   ```

#### Option B: Ollama (Local) 🏠

**Why Ollama?**
- 100% free
- Works offline
- Complete privacy
- No API dependencies

**Setup**:
1. Install Ollama: https://ollama.com/download
2. Pull model:
   ```bash
   ollama pull llama3.2
   ```
3. Start server:
   ```bash
   ollama serve
   ```
4. Create `.env` file:
   ```bash
   LLM_PROVIDER=ollama
   ```

### Step 3: Verify Setup

```bash
python test_setup.py
```

### Step 4: Start Using

```bash
python query.py
```

---

## Detailed Comparison

| Feature | Groq | Ollama |
|---------|------|--------|
| Speed | ⚡ 1-2 sec/query | 🐌 10-15 sec/query |
| Cost | 💰 Free (generous) | 💰 Free (unlimited) |
| Quality | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Setup | ✅ 30 seconds | ⚠️ 5 minutes |
| Internet | Required | Not required |
| Hardware | None | 8GB+ RAM |

**Recommendation**: Use **Groq** for best experience (speed + quality)

---

## Example Usage

```bash
$ python query.py

================================================================================
Florida Masonic Law Digital Assistant
================================================================================

Initializing search engine with LLM integration...
✓ Search engine initialized with LLM support (groq)!

You can now ask questions about Florida Masonic Law.
The AI will analyze the relevant sections and provide a synthesized answer.
Type 'quit' or 'exit' to end the session.

Your question: What are the requirements for becoming a Master Mason?

Searching and analyzing...

================================================================================
ANSWER
================================================================================
According to the Florida Masonic Law Digest, to become a Master Mason, 
a candidate must go through a structured process overseen by a committee 
of three Brethren with knowledge, dedication, and tact, with at least one 
being a Past Master who serves as Chairman (Page 289). The committee is 
appointed by the Worshipful Master and is responsible for evaluating and 
reporting on the candidate's readiness...

================================================================================
SOURCES: Pages 289, 171, 290
CONFIDENCE: 85%
================================================================================
```

---

## Troubleshooting

### "groq package not installed"
```bash
pip install groq
```

### "Groq API key not found"
1. Get key from: https://console.groq.com
2. Add to `.env`:
   ```
   GROQ_API_KEY=your_key_here
   ```

### "Ollama is not running"
```bash
ollama serve
```

### "Model not found"
```bash
ollama pull llama3.2
```

### Slow responses with Ollama
- Normal! Ollama is 10x slower than Groq
- Consider switching to Groq for better speed

---

## Switching Providers

You can switch between providers anytime by editing `.env`:

**Switch to Groq**:
```bash
LLM_PROVIDER=groq
GROQ_API_KEY=your_key_here
```

**Switch to Ollama**:
```bash
LLM_PROVIDER=ollama
```

No code changes needed!

---

## Cost Analysis

### Groq
- **Free Tier**: 30 requests/min, 6,000 tokens/min
- **Your Usage**: ~500 tokens/query
- **Free Queries**: ~12 per minute (plenty!)
- **Paid (if needed)**: $0.59 per 1M tokens = $0.0003/query

### Ollama
- **Cost**: $0 forever
- **Hardware**: You need 8GB+ RAM

**Bottom Line**: Both are essentially free for your use case!

---

## Performance Tips

### For Groq
- First query may take 2-3 seconds (model loading)
- Subsequent queries: 1-2 seconds
- No optimization needed

### For Ollama
- Keep `ollama serve` running in background
- First query: 15-20 seconds (model loading)
- Subsequent queries: 10-15 seconds
- Use smaller models for faster responses (phi3)

---

## Next Steps

1. ✅ Install dependencies
2. ✅ Choose provider (Groq recommended)
3. ✅ Configure `.env`
4. ✅ Run `python test_setup.py`
5. ✅ Start querying with `python query.py`

**Need help?** See:
- [LLM_COMPARISON.md](LLM_COMPARISON.md) - Detailed provider comparison
- [ARCHITECTURE.md](ARCHITECTURE.md) - System architecture
- [README.md](README.md) - Full documentation

---

## Summary

**For Speed & Quality**: Use **Groq** (recommended)
- Get API key: https://console.groq.com
- Add to `.env`: `GROQ_API_KEY=your_key`
- Done! 🚀

**For Privacy & Offline**: Use **Ollama**
- Install: https://ollama.com/download
- Run: `ollama serve`
- Pull model: `ollama pull llama3.2`
- Done! 🏠

Both work great - choose based on your priorities!
