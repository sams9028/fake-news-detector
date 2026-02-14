# 🔍 AI-Powered Fake News Detector

Detect misinformation using Claude AI in real-time.

![Status](https://img.shields.io/badge/Status-Active-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Claude](https://img.shields.io/badge/AI-Claude%203.5%20Haiku-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🌟 Features

- 🤖 **Claude AI Analysis** - Powered by Anthropic's Claude 3.5 Haiku
- ⚡ **Real-time Detection** - Results in 2-3 seconds
- 🎯 **Multi-Signal Analysis** - AI + pattern recognition
- 📊 **Explainable Results** - Shows reasoning and red flags
- 🌐 **Web Interface** - Beautiful Gradio UI

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Claude API key (get free $5 credits at [console.anthropic.com](https://console.anthropic.com))

### Installation
```bash
# 1. Clone the repository
git clone https://github.com/YOUR-USERNAME/fake-news-detector.git
cd fake-news-detector

# 2. Create virtual environment
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup API key
# Copy .env.example to .env
cp .env.example .env

# Edit .env and add your Claude API key:
# ANTHROPIC_API_KEY=sk-ant-api03-your-actual-key

# 5. Run the application
python app.py
```

The app will open automatically in your browser at `http://localhost:7860`

## 🛠️ Tech Stack

| Technology | Purpose | Why This Choice |
|------------|---------|-----------------|
| **Python** | Core language | Easy to learn, rich AI ecosystem |
| **Gradio** | Web interface | 5-minute setup, beautiful UI |
| **Claude 3.5 Haiku** | AI model | Fast, accurate, cost-effective |

## 📊 How It Works
```
User Input
    ↓
┌─────────────────────────┐
│  Pattern Detection      │ → Clickbait check
│  (Rule-based)          │ → Sensational language
└─────────────────────────┘
    ↓
┌─────────────────────────┐
│  Claude AI Analysis     │ → Credibility assessment
│  (LLM)                 │ → Reasoning & red flags
└─────────────────────────┘
    ↓
┌─────────────────────────┐
│  Risk Scoring           │ → Weighted fusion
│  (Algorithm)           │ → Final verdict
└─────────────────────────┘
    ↓
Results + Verification Steps
```

### Detection Layers

1. **Clickbait Detection** (Rule-based)
   - Patterns: "You won't believe...", "One weird trick..."
   - Score: 0-100%

2. **Sensational Language** (NLP)
   - Keywords: "BREAKING", "URGENT", "SHOCKING"
   - Score: 0-100%

3. **AI Credibility Check** (Claude)
   - Deep semantic analysis
   - Reasoning and red flags
   - Score: 0-100

4. **Fusion Algorithm**
   - Weighted combination: AI (60%) + Patterns (40%)
   - Final risk score: 0-100%

## 🎯 Example Usage

### Input
```
"BREAKING: Scientists discover one weird trick that doctors don't want you to know!"
```

### Output
```
🔴 HIGH RISK - 87%

Red Flags:
- Multiple clickbait phrases detected
- No credible sources mentioned
- Sensational language without evidence

Recommendation: DO NOT SHARE
```

## 📁 Project Structure
```
fake-news-detector/
├── app.py                 # Main application
├── requirements.txt       # Python dependencies
├── .env                   # API keys (NOT in git)
├── .env.example          # Template for .env
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## 🔒 Security Notes

⚠️ **IMPORTANT:** Never commit your `.env` file to git!

- ✅ `.env` is in `.gitignore` (protected)
- ✅ `.env.example` is safe to share (no real keys)
- ✅ Always use environment variables for secrets

## 🌐 Deployment

### Deploy to Hugging Face Spaces (FREE!)

1. Go to [huggingface.co/spaces](https://huggingface.co/spaces)
2. Create new Space (choose Gradio)
3. Upload `app.py` and `requirements.txt`
4. Add secret: `ANTHROPIC_API_KEY` in Settings → Repository secrets
5. Done! Your app is live

### Deploy to Streamlit Cloud (Alternative)

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repository
4. Add secrets in dashboard
5. Deploy

## 🔮 Future Enhancements

- [ ] Image analysis (deepfake detection)
- [ ] Video analysis
- [ ] Multi-language support
- [ ] Browser extension
- [ ] Source credibility checking
- [ ] Fact-check database integration
- [ ] Historical tracking
- [ ] API endpoint

## ⚠️ Limitations

- Educational tool, not professional fact-checking
- AI can make mistakes
- Best with English text
- Requires internet connection
- Rate limited by API (but generous free tier)

## 🎓 Learning Resources

Built this project to learn:
- AI/ML application development
- API integration
- Web UI development with Python
- Practical NLP implementation

**Time to build:** 2 days  
**Lines of code:** ~300  
**Complexity:** Intermediate

## 📄 License

MIT License - Free to use, modify, and distribute

## 👨‍💻 Author

**[Your Name]**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- [Anthropic](https://www.anthropic.com/) - Claude API
- [Gradio](https://gradio.app/) - UI framework
- [Hugging Face](https://huggingface.co/) - Hosting

## 📞 Support

Issues? Questions?
- 🐛 [Report a bug](https://github.com/YOUR-USERNAME/fake-news-detector/issues)
- 💬 [Start a discussion](https://github.com/YOUR-USERNAME/fake-news-detector/discussions)

---

⭐ **Star this repo if you find it useful!**

Built with ❤️ and Claude AI