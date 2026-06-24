from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()


def analyze_sentiment(posts):

    scores = []

    for post in posts:

        text = post.title + " " + post.body

        sentiment = analyzer.polarity_scores(text)

        scores.append(sentiment["compound"])

    avg_score = sum(scores) / len(scores)

    if avg_score >= 0.05:
        return "Positive"

    elif avg_score <= -0.05:
        return "Negative"

    else:
        return "Neutral"