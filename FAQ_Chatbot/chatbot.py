import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ data
with open("faq.json", "r") as file:
    data = json.load(file)

questions = [item["question"] for item in data]
answers = [item["answer"] for item in data]

# Convert questions to vectors
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(questions)

print("Simple FAQ Chatbot")
print("Type 'exit' to quit")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Chatbot: Bye!")
        break

    user_vector = vectorizer.transform([user])
    result = cosine_similarity(user_vector, vectors)

    index = result.argmax()
    print("Chatbot:", answers[index])