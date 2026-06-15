"""
Code Reviewer Web Application
Senior-level code review tool supporting Python and JavaScript/TypeScript
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from code_reviewer import CodeReviewer
import json

app = Flask(__name__)
CORS(app)


@app.route("/")
def index():
    """Serve the main page."""
    return render_template("index.html")


@app.route("/api/review", methods=["POST"])
def review_code():
    """
    API endpoint for code review.
    Expected JSON payload:
    {
        "code": "code string",
        "language": "python" or "javascript" or "typescript"
    }
    """
    try:
        data = request.get_json()

        if not data:
            return (
                jsonify({"error": "No JSON payload provided"}),
                400,
            )

        code = data.get("code", "").strip()
        language = data.get("language", "").strip()

        if not code:
            return jsonify({"error": "No code provided"}), 400

        if not language:
            return jsonify({"error": "No language specified"}), 400

        # Validate language
        if language.lower() not in ["python", "javascript", "typescript"]:
            return (
                jsonify(
                    {
                        "error": f"Unsupported language: {language}. "
                        "Supported: python, javascript, typescript"
                    }
                ),
                400,
            )

        # Perform review
        reviewer = CodeReviewer(language)
        review_result = reviewer.review(code)

        return jsonify(review_result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
