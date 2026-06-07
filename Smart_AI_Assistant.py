import random
import datetime

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


# Train Classification Model

iris = load_iris()

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = DecisionTreeClassifier()

model.fit(X_train, y_train)


# Movie Recommendation Data

movies = {
    "John Wick": ["action"],
    "Mad Max": ["action", "sci-fi"],
    "Mission Impossible": ["action"],
    "The Conjuring": ["horror"],
    "IT": ["horror"],
    "Interstellar": ["sci-fi"],
    "Avatar": ["sci-fi"],
    "Titanic": ["romance"],
    "The Notebook": ["romance"],
    "Hangover": ["comedy"],
    "Mr Bean": ["comedy"],
    "Deadpool": ["action", "comedy"],
    "Avengers Endgame": ["action", "sci-fi"],
    "Doctor Strange": ["action", "sci-fi"],
    "Insidious": ["horror"],
    "The Mask": ["comedy"]
}


# Chatbot Responses

greetings = [
    "Hello!",
    "Hi there!",
    "Hey! Nice to meet you!"
]


# Functions

def movie_recommendation():

    print("\n===== Movie Recommendation =====")

    print("Available Genres:")
    print("Action, Comedy, Horror, Sci-Fi, Romance")

    user_input = input(
        "\nEnter your favorite genres: "
    )

    preferences = [
        genre.strip().lower()
        for genre in user_input.split(",")
    ]

    recommendations = []

    for movie, genres in movies.items():

        score = 0

        for pref in preferences:

            if pref in genres:
                score += 1

        if score > 0:
            recommendations.append((movie, score))

    recommendations.sort(
        key=lambda x: x[1],
        reverse=True
    )

    top_5 = recommendations[:5]

    print("\nTop 5 Recommended Movies")
    print("-" * 35)

    if top_5:

        rank = 1

        for movie, score in top_5:

            print(
                f"{rank}. {movie} | Similarity Score = {score}"
            )

            rank += 1

    else:
        print("No matching movies found.")


def classify_flower():

    print("\n===== Iris Classification =====")

    try:

        sepal_length = float(
            input("Sepal Length: ")
        )

        sepal_width = float(
            input("Sepal Width: ")
        )

        petal_length = float(
            input("Petal Length: ")
        )

        petal_width = float(
            input("Petal Width: ")
        )

        prediction = model.predict([
            [
                sepal_length,
                sepal_width,
                petal_length,
                petal_width
            ]
        ])

        flower_name = iris.target_names[
            prediction[0]
        ]

        print(
            f"\nPredicted Flower: {flower_name}"
        )

    except:
        print(
            "Invalid input. Please enter numbers only."
        )


def chatbot_response(user_input):

    if user_input in ["hello", "hi", "hey"]:

        print(
            "Assistant:",
            random.choice(greetings)
        )

    elif "name" in user_input:

        print(
            "Assistant: My name is Smart AI Assistant 🤖"
        )

    elif "how are you" in user_input:

        print(
            "Assistant: I'm doing great today 😎"
        )

    elif "time" in user_input:

        current_time = datetime.datetime.now().strftime(
            "%H:%M:%S"
        )

        print(
            "Assistant: Current time is",
            current_time
        )

    elif "date" in user_input:

        current_date = datetime.datetime.now().strftime(
            "%Y-%m-%d"
        )

        print(
            "Assistant: Today's date is",
            current_date
        )

    elif user_input == "help":

        print("""
Available Commands:

Movie Recommendation:
- recommend movie
- movie recommendation

Classification:
- classify flower
- iris classification

Chat:
- hello
- hi
- what is your name
- how are you
- time
- date
- bye
        """)

    else:

        print(
            "Assistant: Sorry, I don't understand."
        )


## Main Program

print("=" * 35)
print("        SMART AI ASSISTANT")
print("=" * 35)

print("""
I can help you with:

• Movie Recommendations
• Iris Flower Classification
• General Chat

Examples:
- recommend movie
- classify flower
- hello
- time
- date
- help
- bye
""")

while True:

    user_input = input(
        "\nYou: "
    ).lower()

    if user_input in [
        "bye",
        "exit",
        "quit"
    ]:

        print(
            "Assistant: Goodbye 👋"
        )

        break

    elif (
        "recommend" in user_input
        or "movie" in user_input
        or "film" in user_input
    ):

        movie_recommendation()

    elif (
        "classify" in user_input
        or "classification" in user_input
        or "iris" in user_input
        or "flower" in user_input
        or "predict" in user_input
    ):

        classify_flower()

    else:

        chatbot_response(user_input)