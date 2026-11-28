
import os
from flask import Flask, request, render_template_string

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 500 * 1024 * 1024

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ClipMaster AI</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    background: #101522;
    color: white;
    font-family: Arial, sans-serif;
}
main {
    max-width: 650px;
    margin: 55px auto;
    padding: 20px;
}
header { text-align: center; margin-bottom: 35px; }
h1 { color: #56a8ff; font-size: 36px; }
p { color: #b9c4d5; line-height: 1.6; }
.panel {
    background: #1b2638;
    padding: 22px;
    border-radius: 16px;
}
label { display: block; margin: 18px 0 8px; }
input, select, button {
    width: 100%;
    padding: 14px;
    border-radius: 9px;
    border: 0;
    font-size: 16px;
}
input, select {
    background: #edf2f8;
    color: #111;
}
button {
    margin-top: 22px;
    background: #2788ed;
    color: white;
    font-weight: bold;
}
.note { font-size: 13px; margin-top: 18px; }
</style>
</head>
<body>
<main>
<header>
<h1>ClipMaster AI</h1>
<p>Turn long videos into engaging short clips.</p>
</header>
<section class="panel">
<form method="POST">
<label>YouTube video link</label>
<input type="url" name="video_url"
placeholder="Paste your YouTube link">

<label>Or upload a video</label>
<input type="file" name="video_file"
accept="video/*" disabled>

<label>Clip duration</label>
<select name="duration">
<option value="10">10 seconds</option>
<option value="30">30 seconds</option>
<option value="60">1 minute</option>
<option value="180">3 minutes</option>
<option value="300">5 minutes</option>
<option value="600">10 minutes</option>
<option value="1200">20 minutes</option>
</select>

<label>Clipping mode</label>
<select name="mode">
<option value="smart">Smart highlights</option>
<option value="split">Split video evenly</option>
</select>

<label>Video format</label>
<select name="format">
<option value="9:16">Vertical 9:16</option>
<option value="16:9">Landscape 16:9</option>
</select>

<button type="submit">Start clipping</button>
</form>
<p class="note">
Lightweight interface. Video processing will be added next.
</p>
</section>
</main>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        return "ClipMaster AI is being prepared. Video processing will be connected next."
    return render_template_string(HTML)

@app.route("/health")
def health():
    return {"status": "online", "app": "ClipMaster AI"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
