from flask import Blueprint, request, jsonify
from services.ai_service import analyze_mood

suggest_bp = Blueprint("suggest", __name__)

@suggest_bp.route("/suggest", methods=["POST"])
def suggest():

    data = request.json
    mood = data.get("mood")

    activities = analyze_mood(mood)

    return jsonify({
        "mood": mood,
        "activities": activities
    })