from EmotionDetection import emotion_detector

def test_emotion_detector():
    result = emotion_detector("I am glad this works")
    assert "dominant emotion" in result