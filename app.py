"""
app.py
Main entry point and Flask interface for the Pitch Visualizer.
"""

import os
from flask import Flask, render_template_string, request, session, redirect, url_for
from dotenv import load_dotenv

from segmenter import TextSegmenter
from prompt_engineer import PromptEngineer, AVAILABLE_STYLES
from image_generator import ImageGenerator

# Ensure explicit parsing of local dot-envs
load_dotenv()

app = Flask(__name__)
# Crucial for reading/writing object states to Session variables between routes
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "development_fallback_secret_123")

# Auto-instantiate logic clusters
segmenter = TextSegmenter()
prompt_engineer = PromptEngineer()
image_generator = ImageGenerator()

# Helper template string for the landing configuration page
INDEX_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pitch Visualizer Configuration</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #0d0d0d; color: #ececec; margin: 0; display: flex; justify-content: center; align-items: center; min-height: 100vh; }
        .container { background-color: #1a1a1a; padding: 2.5rem; border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.5); border: 1px solid #333; width: 100%; max-width: 750px; }
        h1 { margin-top: 0; color: #fff; font-size: 2.2rem; }
        textarea { width: 100%; height: 200px; padding: 1.2rem; background-color: #262626; border: 1px solid #444; border-radius: 8px; color: #fff; box-sizing: border-box; resize: vertical; margin-bottom: 1.5rem; font-size: 1.1rem;}
        textarea:focus { outline: none; border-color: #4f46e5; }
        .options { display: flex; gap: 1.5rem; margin-bottom: 2rem; flex-wrap: wrap; }
        .option-group { flex: 1; min-width: 200px; }
        label { display: block; margin-bottom: 0.5rem; color: #aaa; font-weight: 500; }
        select { width: 100%; padding: 0.8rem; background-color: #262626; border: 1px solid #444; border-radius: 8px; color: #fff; font-size: 1rem;}
        button { width: 100%; padding: 1.2rem; background-color: #4f46e5; color: white; border: none; border-radius: 8px; font-size: 1.2rem; font-weight: bold; cursor: pointer; transition: background-color 0.2s; }
        button:hover { background-color: #4338ca; }
        .loading { display: none; text-align: center; margin-top: 1.5rem; color: #a5b4fc; font-weight: 500;}
        .spinner { border: 4px solid rgba(255,255,255,0.1); border-left-color: #4f46e5; border-radius: 50%; width: 24px; height: 24px; animation: spin 1s linear infinite; display: inline-block; vertical-align: middle; margin-right: 10px; }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎥 Pitch Visualizer</h1>
        <p style="color: #aaa; margin-bottom: 2rem; font-size: 1.1rem;">Turn your narrative blocks into a cinematic storyboard workflow.</p>
        
        <form id="genForm" action="/generate" method="POST" onsubmit="showLoading()">
            <textarea name="text" placeholder="Paste your narrative history or product pitch here..." required></textarea>
            
            <div class="options">
                <div class="option-group">
                    <label>Visual Style Override</label>
                    <select name="style">
                        {% for st in styles %}
                        <option value="{{ st }}">{{ st|title }}</option>
                        {% endfor %}
                    </select>
                </div>
                <div class="option-group">
                    <label>Generation Engine Backend</label>
                    <select name="backend">
                        <option value="gemini">Gemini Imagen 3 (Google AI)</option>
                        <option value="hf">Hugging Face (Free Tier API)</option>
                    </select>
                </div>
            </div>
            
            <button type="submit" id="submitBtn">Generate Storyboard</button>
            <div id="loading" class="loading">
                <div class="spinner"></div> Engaging Google Cloud APIs securely. This may take 30-90 seconds...
            </div>
        </form>
    </div>
    
    <script>
        function showLoading() {
            document.getElementById('submitBtn').style.display = 'none';
            document.getElementById('loading').style.display = 'block';
        }
    </script>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    """Renders main setup configuration panel"""
    return render_template_string(INDEX_TEMPLATE, styles=AVAILABLE_STYLES)

@app.route("/generate", methods=["POST"])
def generate():
    """
    Executes the pipeline synchronously.
    1. Fragment narrative map
    2. Loop fragments -> Prompt Injection + Graphic Pipeline
    3. Save artifacts dynamically
    """
    text = request.form.get("text")
    style = request.form.get("style", "photorealistic")
    backend = request.form.get("backend", "gemini")
    
    if not text:
        return redirect(url_for('index'))
        
    try:
        # Generate raw boundary list mapping
        segments = segmenter.segment(text)
        
        results = []
        for segment in segments:
            idx = segment["index"]
            seg_text = segment["text"]
            
            # Subsystem call: Create robust descriptor
            prompt = prompt_engineer.enhance(seg_text, style=style)
            
            # Subsystem call: Invoke model parameters dynamically and save locally to buffer folder
            image_path = image_generator.generate(prompt, idx, backend=backend)
            
            # Map parameters for Jinja layout injection
            results.append({
                "index": idx,
                "text": seg_text,
                "prompt": prompt,
                "image": "/" + image_path.replace("\\", "/") # Guarantee URLs pass safely on Windows
            })
            
        # Register mapping variables into Flask generic sessions storage
        session['storyboard_results'] = results
        return redirect(url_for('storyboard'))
        
    except Exception as e:
        error_msg = str(e)
        hint = ""
        if "API key" in error_msg or "not available" in error_msg:
            hint = "<br><strong>Hint:</strong> Please check your .env file and ensure GEMINI_API_KEY or HUGGINGFACE_API_KEY is correctly set."
        return f"""
        <div style="font-family: sans-serif; padding: 2rem; background: #1a1a1a; color: #ff5555; border-radius: 8px; border: 1px solid #333;">
            <h3>🚨 Pipeline Execution Failure</h3>
            <p>{error_msg}</p>
            <p style="color: #aaa;">{hint}</p>
            <a href="/" style="color: #4f46e5; text-decoration: none; font-weight: bold;">← Back to Config</a>
        </div>
        """, 500

@app.route("/storyboard", methods=["GET"])
def storyboard():
    """Checks session cache and loads mapping interface HTML."""
    results = session.get('storyboard_results')
    if not results:
        # Redirect clean back if manual request made directly via URL without prior flow tracking
        return redirect(url_for('index'))
        
    # Read the explicit HTML file located inside the `templates` directory
    with open(os.path.join("templates", "storyboard.html"), "r") as f:
        template_str = f.read()
        
    return render_template_string(template_str, results=results)


if __name__ == "__main__":
    print("-" * 40)
    print("🚀 Starting Pitch Visualizer...")
    print("📍 Local Server: http://127.0.0.1:5001")
    print("-" * 40)
    app.run(debug=True, port=5001)
