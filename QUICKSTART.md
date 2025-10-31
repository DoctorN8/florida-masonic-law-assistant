# 🚀 Quick Start Guide

Get the Florida Masonic Law Digital Assistant running in 5 minutes!

---

## Option 1: Web Interface (Recommended)

### Step 1: Install Dependencies
```bash
cd "Florida Masonic Law Assistant/Second Try"
pip install -r requirements.txt
```

### Step 2: Configure API Key
Create a `.env` file:
```bash
GROQ_API_KEY=your_groq_api_key_here
LLM_PROVIDER=groq
LLM_MODEL=llama-3.3-70b-versatile
```

Get your free API key from: https://console.groq.com

### Step 3: Launch Web Interface
```bash
python start_web.py
```

### Step 4: Open Browser
Navigate to: **http://localhost:7860**

---

## Option 2: Command Line Interface

```bash
python query.py
```

Type your questions and get instant answers with page citations!

---

## Option 3: Docker (Easiest)

### Prerequisites
- Docker installed
- Docker Compose installed

### Steps
```bash
# 1. Create .env file with your API key
echo "GROQ_API_KEY=your_key_here" > .env

# 2. Start the container
docker-compose up -d

# 3. Access at http://localhost:7860
```

---

## Testing Your Installation

Try these example questions:

1. **"What are the requirements for becoming a Master Mason?"**
2. **"Who can drink alcohol in the Lodge building?"**
3. **"What are the duties of the Grand Master?"**

You should see:
- ✅ Detailed answers
- ✅ Page citations
- ✅ Confidence scores

---

## Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### "GROQ_API_KEY not found"
Make sure your `.env` file exists and contains:
```
GROQ_API_KEY=your_actual_key_here
```

### Port 7860 already in use
Change the port in `start_web.py`:
```python
demo.launch(server_port=8080)  # Use different port
```

---

## Next Steps

- 📖 Read [DEPLOYMENT.md](DEPLOYMENT.md) for cloud deployment options
- 🏗️ Read [ARCHITECTURE.md](ARCHITECTURE.md) to understand the system
- 🔧 Customize the interface in `src/main.py`

---

**Need help?** Check the logs for detailed error messages.
