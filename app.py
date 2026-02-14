"""
AI-Powered Fake News Detector
Using Claude API (Anthropic)
"""

import gradio as gr
import anthropic
import os
from dotenv import load_dotenv
import re
from datetime import datetime

# Load environment variables
load_dotenv()

# Initialize Claude client
client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

def analyze_text(text):
    """
    Main analysis function - calls Claude AI
    """
    if not text or len(text.strip()) < 20:
        return "⚠️ Please enter at least 20 characters of text to analyze."
    
    # Quick pre-checks (no AI needed)
    clickbait_score = check_clickbait(text)
    sensational_score = check_sensational_language(text)
    
    # Call Claude AI for deep analysis
    try:
        analysis = get_claude_analysis(text)
        
        # Calculate final score
        final_score = calculate_risk_score(
            analysis, 
            clickbait_score, 
            sensational_score
        )
        
        # Format output
        return format_results(
            text,
            analysis,
            final_score,
            clickbait_score,
            sensational_score
        )
        
    except Exception as e:
        return f"❌ Error: {str(e)}\n\nMake sure your ANTHROPIC_API_KEY is set correctly in .env file"


def check_clickbait(text):
    """
    Check for clickbait patterns (simple rules)
    """
    clickbait_phrases = [
        r"you won't believe",
        r"what happens next",
        r"doctors hate",
        r"one weird trick",
        r"shocking",
        r"this is why",
        r"number \d+ will",
        r"everyone is talking",
        r"gone wrong",
        r"must see"
    ]
    
    score = 0
    for phrase in clickbait_phrases:
        if re.search(phrase, text.lower()):
            score += 1
    
    return min(score / len(clickbait_phrases), 1.0)


def check_sensational_language(text):
    """
    Check for sensational/emotional language
    """
    sensational_words = [
        "breaking", "urgent", "alert", "warning", "danger",
        "miracle", "secret", "hidden", "exposed", "revealed",
        "scandal", "crisis", "disaster", "catastrophe"
    ]
    
    count = sum(1 for word in sensational_words if word in text.lower())
    return min(count / 5, 1.0)


def get_claude_analysis(text):
    """
    Get AI analysis from Claude
    """
    prompt = f"""Analyze this text for misinformation and credibility.

TEXT TO ANALYZE:
{text[:2000]}

Provide a JSON response with:
1. "credibility_score": 0-100 (0=completely fake, 100=highly credible)
2. "reasoning": Brief explanation in 2-3 sentences
3. "red_flags": Array of 2-3 specific concerns (or empty array if credible)
4. "verification_steps": Array of 2-3 ways to verify this claim

Be direct and concise. Respond ONLY with valid JSON, no markdown formatting."""

    message = client.messages.create(
        model="claude-3-5-haiku-20241022",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    
    return message.content[0].text


def calculate_risk_score(claude_analysis, clickbait_score, sensational_score):
    """
    Combine all signals into final risk score
    """
    # Try to extract credibility score from Claude's response
    try:
        import json
        # Remove markdown code blocks if present
        clean_analysis = claude_analysis.strip()
        if clean_analysis.startswith("```"):
            clean_analysis = clean_analysis.split("```")[1]
            if clean_analysis.startswith("json"):
                clean_analysis = clean_analysis[4:]
        
        claude_data = json.loads(clean_analysis)
        claude_credibility = claude_data.get("credibility_score", 50) / 100
    except:
        # If JSON parsing fails, estimate from text
        if "credible" in claude_analysis.lower() or "reliable" in claude_analysis.lower():
            claude_credibility = 0.7
        elif "fake" in claude_analysis.lower() or "false" in claude_analysis.lower():
            claude_credibility = 0.3
        else:
            claude_credibility = 0.5
    
    # Weighted combination (Claude AI is most important)
    risk_score = (
        (1 - claude_credibility) * 0.6 +  # 60% weight to AI
        clickbait_score * 0.2 +            # 20% to clickbait
        sensational_score * 0.2             # 20% to sensational
    )
    
    return risk_score


def format_results(text, claude_analysis, risk_score, clickbait_score, sensational_score):
    """
    Format output nicely
    """
    # Determine risk level
    if risk_score > 0.7:
        risk_badge = "🔴 **HIGH RISK**"
        recommendation = "⚠️ **DO NOT SHARE** - This content shows strong signs of misinformation. Verify with trusted sources."
    elif risk_score > 0.4:
        risk_badge = "🟡 **MEDIUM RISK**"
        recommendation = "⚡ **VERIFY FIRST** - Some questionable elements detected. Cross-check facts before trusting."
    else:
        risk_badge = "🟢 **LOW RISK**"
        recommendation = "✅ **Appears Credible** - But always verify important claims with primary sources."
    
    # Parse Claude's analysis for display
    try:
        import json
        # Clean up markdown if present
        clean_analysis = claude_analysis.strip()
        if clean_analysis.startswith("```"):
            clean_analysis = clean_analysis.split("```")[1]
            if clean_analysis.startswith("json"):
                clean_analysis = clean_analysis[4:]
        
        claude_data = json.loads(clean_analysis)
        reasoning = claude_data.get("reasoning", "Analysis completed.")
        red_flags = claude_data.get("red_flags", [])
        verification = claude_data.get("verification_steps", [])
        
        red_flags_text = "\n".join([f"- {flag}" for flag in red_flags]) if red_flags else "- None detected"
        verification_text = "\n".join([f"{i+1}. {step}" for i, step in enumerate(verification)]) if verification else "1. Check primary sources"
    except:
        reasoning = claude_analysis
        red_flags_text = "- See AI analysis below"
        verification_text = "1. Check with fact-checking sites\n2. Verify with original sources"
    
    output = f"""
# {risk_badge} - Misinformation Risk: {risk_score:.0%}

---

## 📊 **Analysis Summary**

**Risk Score:** {risk_score:.0%}

**Claude AI Assessment:**
{reasoning}

**Pattern Detection:**
- Clickbait Score: {clickbait_score:.0%}
- Sensational Language: {sensational_score:.0%}

---

## 🚩 **Red Flags Detected**

{red_flags_text}

---

## ✅ **How to Verify**

{verification_text}

---

## 💡 **Recommendation**

{recommendation}

---

## 🔍 **About This Analysis**

This detector uses:
- 🤖 **Claude 3.5 Haiku** (Anthropic) - Advanced AI reasoning
- 📝 **Pattern Recognition** - Clickbait & sensational language detection
- 🎯 **Multi-Signal Fusion** - Combines multiple indicators

**Analyzed at:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
    
    return output


# Create Gradio Interface
with gr.Blocks(theme=gr.themes.Soft(), title="Fake News Detector") as demo:
    
    gr.Markdown("""
    # 🔍 AI-Powered Fake News Detector
    ### Detect misinformation in seconds using Claude AI
    
    **Tech Stack:** Python • Gradio • Claude (Anthropic)
    """)
    
    with gr.Row():
        with gr.Column(scale=1):
            text_input = gr.Textbox(
                label="📝 Paste Text to Analyze",
                placeholder="Paste a social media post, news headline, or article text here...",
                lines=10
            )
            
            analyze_btn = gr.Button(
                "🔍 Analyze for Misinformation",
                variant="primary",
                size="lg"
            )
            
            gr.Markdown("""
            ### 💡 Try These Examples:
            Click to test the detector
            """)
            
            gr.Examples(
                examples=[
                    ["BREAKING: Scientists discover miracle cure that doctors don't want you to know! This one weird trick will change your life forever. Click to see what happens next!"],
                    ["According to a peer-reviewed study published in Nature Medicine, researchers found a correlation between sleep patterns and cardiovascular health in a sample of 10,000 participants over 5 years."],
                    ["SHOCKING: Government hiding the truth about water! Everyone is talking about this secret they don't want revealed!"],
                    ["The Federal Reserve announced a 0.25% interest rate increase today, citing concerns about inflation. The decision was made after reviewing recent economic data."]
                ],
                inputs=text_input
            )
        
        with gr.Column(scale=1):
            output = gr.Markdown(
                label="Analysis Results",
                value="Results will appear here after analysis..."
            )
    
    analyze_btn.click(
        fn=analyze_text,
        inputs=text_input,
        outputs=output
    )
    
    gr.Markdown("""
    ---
    
    ### 🎯 How It Works
    
    1. **AI Analysis** - Claude 3.5 Haiku evaluates credibility and reasoning
    2. **Pattern Detection** - Identifies clickbait and sensational language
    3. **Risk Scoring** - Combines signals into overall assessment
    4. **Actionable Results** - Clear verdict with verification steps
    
    ### ⚠️ Important Notes
    
    - This is an **educational tool** for demonstration purposes
    - Always **verify important information** with trusted sources
    - AI can make mistakes - use critical thinking
    - Check fact-checking sites like Snopes, PolitiFact, FactCheck.org
    
    ### 🔬 Built With
    
    - **Python** - Core programming
    - **Gradio** - Interactive UI
    - **Claude API** - Anthropic's AI (Claude 3.5 Haiku)
    
    ---
    
    **Created by:** [Your Name] | **GitHub:** [Your Repo Link]
    """)

# Launch
if __name__ == "__main__":
    demo.launch(share=True)