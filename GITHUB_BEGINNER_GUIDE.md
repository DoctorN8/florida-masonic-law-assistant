# 📘 Complete GitHub Hosting Guide for Beginners

This guide will walk you through hosting your Florida Masonic Law Digital Assistant on GitHub, even if you've never used GitHub before.

---

## Part 1: Setting Up GitHub (First Time)

### Step 1: Create a GitHub Account

1. Go to https://github.com
2. Click "Sign up"
3. Follow the registration process
4. Verify your email address

### Step 2: Install Git on Your Computer

**Windows:**
1. Download from: https://git-scm.com/download/win
2. Run the installer
3. Use default settings

**Mac:**
```bash
# Install Homebrew first (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Git
brew install git
```

**Linux:**
```bash
sudo apt-get install git  # Ubuntu/Debian
sudo yum install git      # CentOS/RHEL
```

### Step 3: Configure Git

Open Terminal (Mac/Linux) or Git Bash (Windows):

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## Part 2: Preparing Your Project

### Step 1: Navigate to Your Project

```bash
cd "C:\Users\theth\OneDrive\Documents\Python Scripts\Florida Masonic Law Assistant\Second Try"
```

### Step 2: Verify Important Files Exist

Make sure these files are present:
- ✅ `.gitignore` (prevents committing secrets)
- ✅ `.env.example` (template for API keys)
- ✅ `README.md` (project documentation)
- ✅ `requirements.txt` (dependencies)

### Step 3: Check Your .env File

**IMPORTANT:** Make sure `.env` is listed in `.gitignore`

```bash
# Check if .env is ignored
cat .gitignore | grep .env
```

You should see `.env` in the output. This prevents your API key from being uploaded to GitHub.

---

## Part 3: Uploading to GitHub

### Step 1: Initialize Git Repository

```bash
# Initialize git in your project folder
git init

# Add all files (respects .gitignore)
git add .

# Create first commit
git commit -m "Initial commit: Florida Masonic Law Digital Assistant"
```

### Step 2: Create Repository on GitHub

1. Go to https://github.com
2. Click the **"+"** icon (top right) → **"New repository"**
3. Fill in:
   - **Repository name**: `florida-masonic-law-assistant`
   - **Description**: "AI-powered assistant for Florida Masonic Law queries"
   - **Visibility**: Choose **Public** or **Private**
   - **DO NOT** initialize with README (you already have one)
4. Click **"Create repository"**

### Step 3: Connect Local Project to GitHub

GitHub will show you commands. Copy and run them:

```bash
# Add GitHub as remote
git remote add origin https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

### Step 4: Verify Upload

1. Refresh your GitHub repository page
2. You should see all your files!
3. **VERIFY**: Check that `.env` is NOT visible (only `.env.example` should be there)

---

## Part 4: Deploying to Hugging Face Spaces (FREE)

Now that your code is on GitHub, let's deploy it so anyone can use it!

### Step 1: Create Hugging Face Account

1. Go to https://huggingface.co/join
2. Sign up (free)
3. Verify your email

### Step 2: Create a New Space

1. Go to https://huggingface.co/new-space
2. Fill in:
   - **Owner**: Your username
   - **Space name**: `florida-masonic-law-assistant`
   - **License**: MIT
   - **Select SDK**: **Gradio**
   - **Space hardware**: **CPU basic - Free**
3. Click **"Create Space"**

### Step 3: Connect GitHub to Hugging Face

**Option A: Direct Upload (Easiest)**

1. In your HF Space, click **"Files"** tab
2. Click **"Add file"** → **"Upload files"**
3. Upload these files from your project:
   - `app.py`
   - `start_web.py`
   - `requirements.txt`
   - `.env.example`
   - Entire `src/` folder
   - Entire `data/` folder
4. Click **"Commit changes to main"**

**Option B: Git Sync (Advanced)**

```bash
# Clone your HF Space
git clone https://huggingface.co/spaces/YOUR_HF_USERNAME/florida-masonic-law-assistant
cd florida-masonic-law-assistant

# Copy files from your project
cp -r "C:/Users/theth/OneDrive/Documents/Python Scripts/Florida Masonic Law Assistant/Second Try/"* .

# Commit and push
git add .
git commit -m "Initial deployment"
git push
```

### Step 4: Add Your API Key as Secret

**CRITICAL:** Don't put your API key in the code!

1. In your HF Space, go to **"Settings"** tab
2. Scroll to **"Repository secrets"**
3. Click **"New secret"**
4. Add:
   - **Name**: `GROQ_API_KEY`
   - **Value**: Your actual Groq API key
5. Click **"Save"**

### Step 5: Wait for Build

1. Go to **"App"** tab
2. Wait 2-5 minutes for the space to build
3. Your app will be live at: `https://huggingface.co/spaces/YOUR_USERNAME/florida-masonic-law-assistant`

### Step 6: Test Your Deployment

1. Open your Space URL
2. Try asking: "What are the requirements for becoming a Master Mason?"
3. You should get an answer with page citations!

---

## Part 5: Updating Your Deployment

### When You Make Changes Locally:

```bash
# 1. Make your changes to the code

# 2. Commit changes
git add .
git commit -m "Description of what you changed"

# 3. Push to GitHub
git push origin main

# 4. Update Hugging Face Space
cd path/to/hf-space
git pull https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git main
git push
```

---

## Part 6: Sharing Your Project

### Your Project URLs:

- **GitHub Repository**: `https://github.com/YOUR_USERNAME/florida-masonic-law-assistant`
- **Live Demo**: `https://huggingface.co/spaces/YOUR_USERNAME/florida-masonic-law-assistant`

### Share with Others:

1. **For Users**: Share the Hugging Face Space URL
2. **For Developers**: Share the GitHub repository URL
3. **Add to README**: Update the demo link in your README.md

---

## Troubleshooting

### "Permission denied (publickey)"
```bash
# Use HTTPS instead of SSH
git remote set-url origin https://github.com/YOUR_USERNAME/florida-masonic-law-assistant.git
```

### "Large files detected"
If you get errors about large files:
```bash
# Check file sizes
find . -type f -size +50M

# If data files are too large, use Git LFS
git lfs install
git lfs track "data/*.pkl"
git lfs track "data/faiss_index"
git add .gitattributes
git commit -m "Add Git LFS"
git push
```

### "Build failed on Hugging Face"
1. Check the **"Logs"** tab in your Space
2. Common issues:
   - Missing dependencies → Check `requirements.txt`
   - Missing API key → Check Repository secrets
   - Wrong file paths → Verify `app.py` paths

### "API key not found"
Make sure you added `GROQ_API_KEY` in HF Space settings under "Repository secrets"

---

## Security Checklist

Before pushing to GitHub, verify:

- [ ] `.env` is in `.gitignore`
- [ ] No API keys in any code files
- [ ] `.env.example` has only placeholder values
- [ ] Tested locally before deploying

---

## Next Steps

1. ✅ Code on GitHub
2. ✅ Live demo on Hugging Face
3. 📝 Update README with your demo link
4. 🌟 Get stars on GitHub!
5. 📢 Share with your Masonic community

---

## Getting Help

- **GitHub Issues**: Create an issue in your repository
- **Hugging Face Forums**: https://discuss.huggingface.co
- **Git Documentation**: https://git-scm.com/doc

---

**Congratulations! Your project is now live on the internet! 🎉**
