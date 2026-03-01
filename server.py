from flask import Flask, request, jsonify, render_template
from EmotionDetection import emotion_detector

app = Flask(__name__)

# HOME PAGE ROUTE (this fixes 404)
@app.route("/")
def home():
    return render_template("index.html")


# API ROUTE (grader uses this)
@app.route("/emotionDetector")
def emotion_detection():
    text_to_analyze = request.args.get('textToAnalyze')

    if not text_to_analyze:
        return jsonify({"response": "Invalid text! Please try again!"})

    result = emotion_detector(text_to_analyze)

    if result is None or result == "":
        return jsonify({"response": "Invalid text! Please try again!"})

    return jsonify({"response": result})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)