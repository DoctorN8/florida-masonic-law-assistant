# Deployment Guide - Florida Masonic Law Digital Assistant

This guide covers multiple deployment options for the Florida Masonic Law Digital Assistant.

---

## Table of Contents
1. [Local Deployment (Command Line)](#1-local-deployment-command-line)
2. [Local Web Interface (Gradio)](#2-local-web-interface-gradio)
3. [Cloud Deployment Options](#3-cloud-deployment-options)
4. [Docker Deployment](#4-docker-deployment)
5. [Production Considerations](#5-production-considerations)

---

## 1. Local Deployment (Command Line)

**Already Working!** This is what you've been testing.

### Usage:
```bash
python "Florida Masonic Law Assistant/Second Try/query.py"
```

### Features:
- ✅ Interactive command-line interface
- ✅ LLM-powered responses with page citations
- ✅ Fast semantic search
- ✅ Works offline (if using Ollama)

---

## 2. Local Web Interface (Gradio)

Deploy a web interface accessible via browser.

### Step 1: Check Gradio Installation
```bash
pip install gradio
```

### Step 2: Run the Web Interface
```bash
cd "Florida Masonic Law Assistant/Second Try"
python -m src.main
```

### Step 3: Access the Interface
- Open your browser to: `http://localhost:7860`
- Share link will be generated for temporary public access

### Features:
- 🌐 Web-based interface
- 📱 Mobile-friendly
- 🔗 Shareable temporary link
- 🎨 Clean, professional UI

---

## 3. Cloud Deployment Options

### Option A: Hugging Face Spaces (FREE & EASIEST)

**Best for:** Public deployment, free hosting, no server management

#### Steps:
1. **Create Hugging Face Account**: https://huggingface.co/join
2. **Create a New Space**:
   - Go to: https://huggingface.co/spaces
   - Click "Create new Space"
   - Choose "Gradio" as SDK
   - Name: `florida-masonic-law-assistant`

3. **Upload Files**:
   ```
   florida-masonic-law-assistant/
   ├── app.py                    # Rename src/main.py to app.py
   ├── requirements.txt
   ├── .env                      # Add your GROQ_API_KEY as a Space secret
   ├── data/
   │   ├── processing_metadata.json
   │   ├── faiss_index
   │   └── embeddings.pkl
   └── src/
       ├── __init__.py
       ├── data_loader.py
       ├── embedding_indexer.py
       ├── search.py
       └── llm_generator.py
   ```

4. **Configure Secrets**:
   - In Space settings, add: `GROQ_API_KEY=your_key_here`

5. **Deploy**: Space will auto-deploy and provide a public URL

**Pros:**
- ✅ Free hosting
- ✅ Automatic HTTPS
- ✅ Public URL
- ✅ No server management

**Cons:**
- ⚠️ Limited compute (CPU only on free tier)
- ⚠️ Public by default (can make private)

---

### Option B: Render (FREE TIER AVAILABLE)

**Best for:** Simple deployment with custom domain support

#### Steps:
1. **Create Render Account**: https://render.com
2. **Create New Web Service**:
   - Connect your GitHub repo (or upload files)
   - Choose "Python" environment
   - Build command: `pip install -r requirements.txt`
   - Start command: `python -m src.main`

3. **Environment Variables**:
   - Add `GROQ_API_KEY` in Render dashboard

4. **Deploy**: Render will build and deploy automatically

**Pros:**
- ✅ Free tier available
- ✅ Custom domains
- ✅ Automatic SSL
- ✅ Easy scaling

**Cons:**
- ⚠️ Free tier spins down after inactivity (cold starts)

---

### Option C: Railway (SIMPLE & FAST)

**Best for:** Quick deployment with good free tier

#### Steps:
1. **Create Railway Account**: https://railway.app
2. **New Project** → **Deploy from GitHub**
3. **Add Environment Variables**:
   - `GROQ_API_KEY=your_key_here`
4. **Deploy**: Railway auto-detects Python and deploys

**Pros:**
- ✅ $5 free credit monthly
- ✅ Fast deployment
- ✅ Good performance

**Cons:**
- ⚠️ Requires credit card after free trial

---

### Option D: Google Cloud Run (PAY-AS-YOU-GO)

**Best for:** Production deployment with auto-scaling

#### Prerequisites:
- Google Cloud account
- `gcloud` CLI installed

#### Steps:
1. **Create Dockerfile** (see Docker section below)
2. **Build and Push**:
   ```bash
   gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/masonic-assistant
   ```
3. **Deploy**:
   ```bash
   gcloud run deploy masonic-assistant \
     --image gcr.io/YOUR_PROJECT_ID/masonic-assistant \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --set-env-vars GROQ_API_KEY=your_key_here
   ```

**Pros:**
- ✅ Auto-scaling
- ✅ Pay only for usage
- ✅ Production-ready
- ✅ Custom domains

**Cons:**
- ⚠️ Requires Google Cloud account
- ⚠️ More complex setup

---

## 4. Docker Deployment

### Create Dockerfile

Create `Dockerfile` in project root:

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Gradio default port
EXPOSE 7860

# Set environment variables
ENV GRADIO_SERVER_NAME=0.0.0.0
ENV GRADIO_SERVER_PORT=7860

# Run the application
CMD ["python", "-m", "src.main"]
```

### Build and Run

```bash
# Build image
docker build -t masonic-assistant .

# Run container
docker run -p 7860:7860 \
  -e GROQ_API_KEY=your_key_here \
  masonic-assistant
```

### Docker Compose (Optional)

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  masonic-assistant:
    build: .
    ports:
      - "7860:7860"
    environment:
      - GROQ_API_KEY=${GROQ_API_KEY}
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

Run with:
```bash
docker-compose up -d
```

---

## 5. Production Considerations

### Security

1. **API Key Management**:
   - Never commit `.env` to Git
   - Use environment variables or secrets management
   - Rotate keys regularly

2. **Rate Limiting**:
   - Implement rate limiting to prevent abuse
   - Monitor API usage

3. **Authentication** (Optional):
   - Add user authentication for private deployment
   - Use Gradio's built-in auth:
     ```python
     demo.launch(auth=("username", "password"))
     ```

### Performance

1. **Caching**:
   - FAISS index is already cached
   - Consider caching frequent queries

2. **Monitoring**:
   - Add logging for queries and errors
   - Monitor API usage and costs

3. **Scaling**:
   - For high traffic, consider:
     - Load balancing
     - Multiple instances
     - CDN for static assets

### Cost Optimization

1. **Groq API**:
   - Free tier: 14,400 requests/day
   - Monitor usage in Groq console

2. **Hosting**:
   - Start with free tiers
   - Scale as needed

---

## Quick Deployment Recommendations

### For Personal Use:
→ **Local Gradio** (Free, instant)

### For Small Team/Lodge:
→ **Hugging Face Spaces** (Free, public/private)

### For Production:
→ **Google Cloud Run** or **Railway** (Scalable, reliable)

### For Complete Control:
→ **Docker on VPS** (DigitalOcean, Linode, etc.)

---

## Testing Your Deployment

After deployment, test with these queries:

1. "What are the requirements for becoming a Master Mason?"
2. "Who can drink alcohol in the Lodge building?"
3. "What are the duties of the Grand Master?"

Verify:
- ✅ Responses include page citations
- ✅ Confidence scores are displayed
- ✅ Sources are accurate
- ✅ Response time is acceptable

---

## Troubleshooting

### Issue: "Module not found" errors
**Solution**: Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: "GROQ_API_KEY not found"
**Solution**: Set environment variable:
```bash
export GROQ_API_KEY=your_key_here  # Linux/Mac
set GROQ_API_KEY=your_key_here     # Windows
```

### Issue: Gradio not accessible
**Solution**: Check firewall and use:
```python
demo.launch(server_name="0.0.0.0", server_port=7860)
```

### Issue: Out of memory
**Solution**: 
- Use smaller embedding model
- Reduce `max_results` in search
- Increase server memory

---

## Support

For issues or questions:
1. Check logs for error messages
2. Verify API key is valid
3. Ensure all files are uploaded correctly
4. Test locally first before deploying

---

**Ready to deploy? Start with the Local Web Interface (Option 2) to test, then move to cloud deployment when ready!**
