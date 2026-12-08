from transformers import pipeline

print("TRANSFORMERS SENTIMENT ANALYSIS")
print("--------------------------------")

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

sentences = [
    "I love learning Artificial Intelligence!",
    "I hate wasting my time.",
    "Python is very interesting.",
    "This project is amazing!"
]

results = classifier(sentences)

for sentence, result in zip(sentences, results):
    print("\nSentence:", sentence)
    print("Sentiment:", result["label"])
    print("Confidence:", round(result["score"] * 100, 2), "%")