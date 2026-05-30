from textblob import TextBlob

def ai_prediction(text):

    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        label = "Positive"
    elif polarity < 0:
        label = "Negative"
    else:
        label = "Neutral"

    confidence = round(
        abs(polarity) * 100,
        2
    )

    return label, confidence