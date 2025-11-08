from final import analyze_text
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    source = data.get("source_text", "")
    candidate = data.get("candidate_text", source)
    result = analyze_text(source, candidate)
    return jsonify({"analysis": result})

# For local testing
if __name__ == "__main__":
    app.run(debug=True, port=5000)
