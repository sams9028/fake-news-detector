"""
AI-Powered Fake News Detector - WORKING VERSION
This app uses Claude AI to analyze text for potential misinformation. It combines AI analysis with pattern detection for clickbait and sensational language to provide a risk score and actionable insights.
"""""

import gradio as gr
import anthropic
import os
from dotenv import load_dotenv
import re
from datetime import datetime

load_dotenv()
# ============================================
# PUT YOUR API KEY HERE (between the quotes)
# =======================================
CLAUDE_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
# ============================================
if not CLAUDE_API_KEY:
    raise ValueError("⚠️ Please set your Claude API key in the .env file (line 2) or directly in app.py (line 13).")
# Initialize Claude
client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

def analyze_text(text):
    """Main analysis function"""
    if not text or len(text.strip()) < 20:
        return "⚠️ Please enter at least 20 characters of text to analyze."
    
    # Quick pre-checks
    clickbait_score = check_clickbait(text)
    sensational_score = check_sensational_language(text)
    
    try:
        # Call Claude
        message = client.messages.create(
            model="claude-3-5-haiku-20241022",
            max_tokens=1024,
            messages=[{
                "role": "user",
                "content": f"""Analyze this text for misinformation.

TEXT: {text[:2000]}

Provide JSON response with:
1. "credibility_score": 0-100 (0=fake, 100=credible)
2. "reasoning": 2-3 sentences
3. "red_flags": Array of 2-3 concerns (or empty if credible)
4. "verification_steps": Array of 2-3 ways to verify

Respond with ONLY valid JSON, no markdown."""
            }]
        )
        
        claude_response = message.content[0].text
        
        # Calculate risk
        risk_score = calculate_risk(claude_response, clickbait_score, sensational_score)
        
        # Format output
        return format_results(text, claude_response, risk_score, clickbait_score, sensational_score)
        
    except Exception as e:
        return f"""❌ **Error:** {str(e)}

**Troubleshooting:**
1. Check your API key is correct (line 13 in app.py)
2. Make sure you have credits: https://console.anthropic.com/settings/usage
3. Get a new key: https://console.anthropic.com/settings/keys"""

def check_clickbait(text):
    """Check for clickbait patterns"""
    patterns = [
        r"you won't believe", r"what happens next", r"doctors hate",
        r"one weird trick", r"shocking", r"this is why",
        r"number \d+ will", r"everyone is talking", r"gone wrong"
    ]
    score = sum(1 for p in patterns if re.search(p, text.lower()))
    return min(score / len(patterns), 1.0)

def check_sensational_language(text):
    """Check for sensational words"""
    words = ["breaking", "urgent", "alert", "warning", "danger",
             "miracle", "secret", "hidden", "exposed", "revealed"]
    count = sum(1 for word in words if word in text.lower())
    return min(count / 5, 1.0)

def calculate_risk(claude_response, clickbait_score, sensational_score):
    """Calculate final risk score"""
    try:
        import json
        clean = claude_response.strip()
        if clean.startswith("```"):
            clean = clean.split("```")[1]
            if clean.startswith("json"):
                clean = clean[4:]
        
        data = json.loads(clean)
        claude_credibility = data.get("credibility_score", 50) / 100
    except:
        if "credible" in claude_response.lower():
            claude_credibility = 0.7
        elif "fake" in claude_response.lower():
            claude_credibility = 0.3
        else:
            claude_credibility = 0.5
    
    return (1 - claude_credibility) * 0.6 + clickbait_score * 0.2 + sensational_score * 0.2

def format_results(text, claude_response, risk_score, clickbait, sensational):
    """Format output nicely"""
    
    # Risk level
    if risk_score > 0.7:
        badge = "🔴 **HIGH RISK**"
        rec = "⚠️ **DO NOT SHARE** - Strong signs of misinformation"
    elif risk_score > 0.4:
        badge = "🟡 **MEDIUM RISK**"
        rec = "⚡ **VERIFY FIRST** - Some questionable elements"
    else:
        badge = "🟢 **LOW RISK**"
        rec = "✅ **Appears Credible** - But verify important claims"
    
    # Parse Claude response
    try:
        import json
        clean = claude_response.strip()
        if clean.startswith("```"):
            clean = clean.split("```")[1]
            if clean.startswith("json"):
                clean = clean[4:]
        
        data = json.loads(clean)
        reasoning = data.get("reasoning", "Analysis completed")
        red_flags = data.get("red_flags", [])
        verification = data.get("verification_steps", [])
        
        flags_text = "\n".join([f"- {flag}" for flag in red_flags]) if red_flags else "- None detected"
        verify_text = "\n".join([f"{i+1}. {step}" for i, step in enumerate(verification)])
    except:
        reasoning = claude_response
        flags_text = "- See analysis below"
        verify_text = "1. Check with fact-checking sites\n2. Verify original sources"
    
    return f"""
# {badge} - Risk Score: {risk_score:.0%}

---

## 📊 Analysis Summary

**Risk Score:** {risk_score:.0%}

**Claude AI Assessment:**
{reasoning}

**Pattern Detection:**
- Clickbait Score: {clickbait:.0%}
- Sensational Language: {sensational:.0%}

---

## 🚩 Red Flags

{flags_text}

---

## ✅ How to Verify

{verify_text}

---

## 💡 Recommendation

{rec}

---

**Analyzed:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Powered by:** Claude 3.5 Haiku
"""

# Create Gradio UI
demo = gr.Blocks(theme=gr.themes.Soft())

with demo:
    gr.Markdown("""
    # 🔍 AI-Powered Fake News Detector
    ### Detect misinformation using Claude AI
    """)
    
    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(
                label="📝 Paste Text to Analyze",
                placeholder="Paste social media post, news article, or claim here...",
                lines=10
            )
            
            analyze_btn = gr.Button("🔍 Analyze", variant="primary", size="lg")
            
            gr.Examples(
                examples=[
                    ["BREAKING: Scientists discover miracle cure that doctors don't want you to know! This one weird trick will change everything!"],
                    ["According to a study published in Nature Medicine, researchers found a correlation between sleep patterns and cardiovascular health."],
                ],
                inputs=text_input
            )
        
        with gr.Column():
            output = gr.Markdown("Results will appear here...")
    
    analyze_btn.click(fn=analyze_text, inputs=text_input, outputs=output)
    
    gr.Markdown("""
    ---
    ### 🎯 How It Works
    1. **AI Analysis** - Claude evaluates credibility
    2. **Pattern Detection** - Identifies clickbait/sensational language
    3. **Risk Scoring** - Combines signals for final assessment
    
    ### ⚠️ Disclaimer
    Educational tool - always verify important information with trusted sources.
    """)

if __name__ == "__main__":
    demo.launch(share=True)