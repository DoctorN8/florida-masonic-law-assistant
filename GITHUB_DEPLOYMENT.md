# 🚀 Deploying to GitHub & Hosting Options

## Step 1: Push to GitHub

### Initial Setup

```bash
cd "Florida Masonic Law Assistant/Second Try"

# Initialize git repository
git init

# Add all files (respects .gitignore)
git add .

# Commit
git commit -m "Initial commit: Florida Masonic Law Digital Assistant"

# Create repository on GitHub (via web interface)
# Then link and push:
git remote add origin https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git
git branch -M main
git push -u origin main
```

### Important: Don't Commit Secrets!

✅ **Safe to commit:**
- Source code (`.py` files)
- `.env.example` (template)
- Documentation (`.md` files)
- `requirements.txt`
- Data files (if < 100MB)

❌ **Never commit:**
- `.env` (contains API keys)
- API keys or secrets
- Large files (> 100MB)

---

## Step 2: Deploy from GitHub

Once on GitHub, you can deploy to various platforms:

### Option A: Hugging Face Spaces (FREE & EASIEST) ⭐

**Perfect for public demos and sharing**

#### Steps:

1. **Create Hugging Face Account**: https://huggingface.co/join

2. **Create New Space**:
   - Go to: https://huggingface.co/new-space
   - Name: `florida-masonic-law-assistant`
   - SDK: **Gradio**
   - Hardware: **CPU basic** (free)

3. **Connect GitHub Repository**:
   ```bash
   # Clone your HF Space
   git clone https://huggingface.co/spaces/YOUR_USERNAME/florida-masonic-law-assistant
   cd florida-masonic-law-assistant
   
   # Add your GitHub repo as remote
   git remote add github https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git
   
   # Pull from GitHub
   git pull github main
   
   # Push to HF Space
   git push origin main
   ```

4. **Add API Key as Secret**:
   - Go to Space Settings → Repository Secrets
   - Add: `GROQ_API_KEY` = `your_key_here`

5. **Create `app.py`** (HF Spaces requirement):
   ```python
   # app.py - Entry point for Hugging Face Spaces
   from src.main import create_interface
   
   demo = create_interface()
   demo.launch()
   ```

6. **Your Space is Live!** 🎉
   - URL: `https://huggingface.co/spaces/YOUR_USERNAME/florida-masonic-law-assistant`
   - Share with anyone!

**Pros:**
- ✅ 100% Free
- ✅ Public URL
- ✅ Auto-deploys on git push
- ✅ Built-in secrets management
- ✅ No server management

---

### Option B: Render (FREE TIER)

**Good for production-ready deployments**

#### Steps:

1. **Create Render Account**: https://render.com

2. **New Web Service**:
   - Click "New +" → "Web Service"
   - Connect GitHub repository
   - Name: `florida-masonic-law-assistant`

3. **Configure Build**:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python start_web.py`
   - **Environment**: Python 3

4. **Add Environment Variables**:
   - `GROQ_API_KEY` = your key
   - `LLM_PROVIDER` = groq
   - `LLM_MODEL` = llama-3.3-70b-versatile

5. **Deploy**: Render auto-deploys on every git push

**Pros:**
- ✅ Free tier available
- ✅ Custom domains
- ✅ Automatic SSL
- ✅ Auto-deploy from GitHub

**Cons:**
- ⚠️ Free tier spins down after 15 min inactivity (cold starts)

---

### Option C: Railway

**Fast deployment with generous free tier**

#### Steps:

1. **Create Railway Account**: https://railway.app

2. **New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Add Environment Variables**:
   - `GROQ_API_KEY`
   - `LLM_PROVIDER`
   - `LLM_MODEL`

4. **Deploy**: Railway auto-detects Python and deploys

**Pros:**
- ✅ $5 free credit monthly
- ✅ Fast deployment
- ✅ Good performance
- ✅ Auto-deploy from GitHub

---

### Option D: Vercel (Serverless)

**Note:** Gradio apps work better on Render/Railway. Vercel is better for Next.js/static sites.

---

### Option E: Self-Hosted (VPS)

**For complete control**

#### On DigitalOcean, Linode, AWS EC2, etc:

```bash
# SSH into your server
ssh user@your-server-ip

# Clone repository
git clone https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git
cd florida-masonic-law-assistant

# Install dependencies
pip install -r requirements.txt

# Create .env file
nano .env
# Add: GROQ_API_KEY=your_key_here

# Run with screen/tmux for persistence
screen -S masonic-app
python start_web.py

# Detach: Ctrl+A, then D
```

**With Docker:**
```bash
# Clone repo
git clone https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git
cd florida-masonic-law-assistant

# Create .env
echo "GROQ_API_KEY=your_key" > .env

# Run with Docker Compose
docker-compose up -d
```

---

## Step 3: Continuous Deployment

### Auto-Deploy on Git Push

Most platforms (HF Spaces, Render, Railway) auto-deploy when you push to GitHub:

```bash
# Make changes locally
git add .
git commit -m "Update feature"
git push origin main

# Platform automatically rebuilds and deploys! 🚀
```

---

## Data Files Consideration

### If Data Files Are Large (> 100MB):

GitHub has a 100MB file size limit. If your data files are too large:

#### Option 1: Use Git LFS (Large File Storage)
```bash
# Install Git LFS
git lfs install

# Track large files
git lfs track "data/*.pkl"
git lfs track "data/faiss_index"

# Commit and push
git add .gitattributes
git add data/
git commit -m "Add data files with LFS"
git push
```

#### Option 2: Store Data Separately
- Upload to Google Drive, Dropbox, or S3
- Download during deployment
- Add download script to startup

#### Option 3: Exclude from Git
```bash
# Add to .gitignore:
data/*.pkl
data/faiss_index
data/embeddings.pkl

# Upload data files directly to hosting platform
```

---

## Recommended Workflow

### For Public Demo:
1. **GitHub** (code repository)
2. **Hugging Face Spaces** (free hosting)
3. Share HF Space URL with users

### For Production:
1. **GitHub** (code repository)
2. **Railway** or **Render** (hosting)
3. Custom domain (optional)

### For Private/Internal:
1. **GitHub Private Repo** (code)
2. **Self-hosted VPS** with Docker
3. VPN or authentication layer

---

## Security Checklist

Before pushing to GitHub:

- [ ] `.env` is in `.gitignore`
- [ ] No API keys in code
- [ ] `.env.example` has placeholder values only
- [ ] Sensitive data excluded
- [ ] `.gitignore` properly configured

---

## Example: Complete Hugging Face Spaces Deployment

```bash
# 1. Push to GitHub
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git
git push -u origin main

# 2. Create app.py for HF Spaces
cat > app.py << 'EOF'
from src.main import create_interface
demo = create_interface()
demo.launch()
EOF

git add app.py
git commit -m "Add HF Spaces entry point"
git push

# 3. Clone HF Space and sync
git clone https://huggingface.co/spaces/YOUR_USERNAME/florida-masonic-law-assistant hf-space
cd hf-space
git remote add github https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git
git pull github main
git push origin main

# 4. Add GROQ_API_KEY in HF Space settings

# 5. Done! Your app is live at:
# https://huggingface.co/spaces/YOUR_USERNAME/florida-masonic-law-assistant
```

---

## Troubleshooting

### "Large files detected"
Use Git LFS or exclude from repository

### "Build failed"
Check `requirements.txt` and Python version

### "API key not found"
Add as environment variable/secret in platform settings

### "Port already in use"
Platform assigns port automatically - don't hardcode

---

## Next Steps

1. ✅ Push code to GitHub
2. ✅ Choose hosting platform
3. ✅ Deploy and test
4. ✅ Share your URL!

**Need help?** Check platform-specific documentation or create an issue on GitHub.
