import os, base64, json
from flask import Flask, request, jsonify, send_from_directory
import requests

ROOT = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder="static", static_url_path="/static")
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024

@app.get("/")
def home():
    return send_from_directory(ROOT, "index.html")

@app.post("/api/identify")
def identify():
    api_key = os.environ.get("AIMLAPI_KEY")
    if not api_key:
        return jsonify(error="Serwerde AIMLAPI_KEY sazlanmandyr. Hosting sazlamalaryna API açaryny goşuň."), 503
    image = request.files.get("image")
    if not image:
        return jsonify(error="Surat faýly iberilmedi."), 400
    mime = image.mimetype or "image/jpeg"
    if not mime.startswith("image/"):
        return jsonify(error="Iberilen faýl surat däl."), 400
    raw = image.read()
    if not raw:
        return jsonify(error="Surat boş."), 400
    encoded = base64.b64encode(raw).decode("ascii")
    model = os.environ.get("AIMLAPI_MODEL", "alibaba/qwen3.7-max")
    prompt = """You are a careful botanist. Identify the plant in the image.
If you cannot identify it reliably, say that clearly and do not invent a species.
Return ONLY valid JSON with these keys:
name (string), confidence (string), description (string), origin (string),
watering (string), sunlight (string), soil (string), temperature (string),
warnings (string), water_pct (number 0-100 or null),
sunlight_pct (number 0-100 or null), health_pct (number 0-100 or null).
The three percentages are approximate care/visible-condition estimates, not sensor measurements.
If the plant or its condition cannot be judged from the photo, use null for the relevant percentage.
Write all descriptive values in Turkmen."""
    payload = {
        "model": model,
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{encoded}"}}
            ]
        }],
        "temperature": 0.2
    }
    try:
        r = requests.post(
            "https://api.aimlapi.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=payload, timeout=90
        )
        if not r.ok:
            try: detail = r.json()
            except Exception: detail = r.text[:500]
            return jsonify(error=f"AIMLAPI jogaby ({r.status_code}): {detail}"), 502
        result = r.json()
        content = result["choices"][0]["message"]["content"]
        if isinstance(content, list):
            content = "".join(x.get("text", "") for x in content if isinstance(x, dict))
        # Accept JSON directly or JSON enclosed in markdown fences.
        cleaned = content.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
        data = json.loads(cleaned)
        if not isinstance(data, dict) or not data.get("name"):
            raise ValueError("AI jogaby garaşylýan JSON gurluşynda däl.")
        return jsonify(data)
    except requests.Timeout:
        return jsonify(error="AIMLAPI jogaby gijä galdy. Täzeden synanyşyň."), 504
    except (KeyError, IndexError, ValueError, json.JSONDecodeError) as e:
        return jsonify(error=f"AI jogabyny okap bolmady: {e}"), 502
    except requests.RequestException as e:
        return jsonify(error=f"AIMLAPI bilen baglanyşyk şowsuz: {e}"), 502

if __name__ == "__main__":
    # Production hosting must provide HTTPS. Debug mode intentionally disabled.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
