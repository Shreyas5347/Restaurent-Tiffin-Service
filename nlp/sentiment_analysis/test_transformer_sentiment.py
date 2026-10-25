from transformers import pipeline

sentiment_pipeline = pipeline(
    "text-classification",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

messages = [
    "The food was delicious.",
    "The delivery was terrible.",
    "I will never order from here again.",
    "The food was okay."
]

for message in messages:
    result = sentiment_pipeline(message)

    print(f"\nMessage: {message}")
    print(f"Result: {result[0]['label']}")
    print(f"Confidence: {result[0]['score']:.3f}")