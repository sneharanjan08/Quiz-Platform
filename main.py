import json
import os

QUIZ_FILE = 'quizzes.json'
SCORES_FILE = 'scores.json'


def load_quizzes():
    if not os.path.exists(QUIZ_FILE):
        print("❌ Quiz file not found!")
        return {}
    with open(QUIZ_FILE, 'r') as file:
        return json.load(file)

def load_scores():
    if not os.path.exists(SCORES_FILE):
        return {}
    with open(SCORES_FILE, 'r') as file:
        return json.load(file)


def save_scores(scores):
    with open(SCORES_FILE, 'w') as file:
        json.dump(scores, file, indent=4)


def start_quiz(username, topic, quiz, scores):
    print(f"\nStarting quiz: {topic}")
    score = 0

    for i, q in enumerate(quiz, 1):
        print(f"\nQ{i}: {q['question']}")
        for idx, option in enumerate(q['options'], 1):
            print(f"{idx}. {option}")

        try:
            choice = int(input("Your answer (1-4): "))
            if q['options'][choice - 1].lower() == q['answer'].lower():
                print("✅ Correct!")
                score += 1
            else:
                print(f"❌ Incorrect! Correct answer: {q['answer']}")
        except (IndexError, ValueError):
            print("Invalid choice. Skipping.")

    print(f"\n🎯 Your score: {score}/{len(quiz)}")

    if username not in scores:
        scores[username] = {}
    scores[username][topic] = score
    save_scores(scores)
    print("Scores saved successfully!\n")


def view_user_scores(username, scores):
    print(f"\n📊 Scores for {username}:")
    user_scores = scores.get(username, {})
    if not user_scores:
        print("No scores found.")
    else:
        for quiz, score in user_scores.items():
            print(f"- {quiz}: {score} points")


def view_leaderboard(scores, quizzes):
    print("\n🏆 Leaderboard (Top 3 per quiz):")
    for quiz in quizzes.keys():
        print(f"\n{quiz}")
        leaderboard = []

        for user, user_scores in scores.items():
            if quiz in user_scores:
                leaderboard.append((user, user_scores[quiz]))

        leaderboard.sort(key=lambda x: x[1], reverse=True)

        if leaderboard:
            for rank, (user, score) in enumerate(leaderboard[:3], 1):
                print(f"{rank}. {user} - {score}")
        else:
            print("No scores yet.")


def main():
    print("🧠 Welcome to the Online Quiz Platform 🧠\n")
    username = input("Enter your name: ").strip()
    quizzes = load_quizzes()
    scores = load_scores()

    while True:
        print("\n📋 Main Menu:")
        print("1. Take a Quiz")
        print("2. View My Scores")
        print("3. View Leaderboard")
        print("4. Exit")

        choice = input("Select an option (1-4): ")

        if choice == '1':
            topics = list(quizzes.keys())
            print("\nAvailable Quizzes:")
            for i, topic in enumerate(topics, 1):
                print(f"{i}. {topic}")

            try:
                selected = int(input("Select a quiz by number: "))
                selected_topic = topics[selected - 1]
                start_quiz(username, selected_topic, quizzes[selected_topic], scores)
            except (IndexError, ValueError):
                print("❌ Invalid selection.")
        elif choice == '2':
            view_user_scores(username, scores)
        elif choice == '3':
            view_leaderboard(scores, quizzes)
        elif choice == '4':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid Choice. Try again!")


if __name__ == "__main__":
    main()
