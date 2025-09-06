import random

def run_quiz():
    quiz = {
        "Who did Vietnam Gain its Independence from?": {
            "options": ["A. United States", "B. Italy", "C. Japan", "D. France"],
            "answer": "D"
        },
        "What is the smallest country in the world?": {
            "options": ["A. Monaco", "B. San Merino", "C. Vatican City", "D. Singapore"],
            "answer": "C"
        },
        "What is the largest animal in the world?": {
            "options": ["A. Elephant", "B. Blue Whale", "C. Giraffe", "D. Shark"],
            "answer": "B"
        },
        "What is the tallest building in the world?": {
            "options": ["A. Merdeka 118", "Taipei 101", "C. Landmark 81", "D. Burj Khalifa"],
            "answer": "D"
        },
        "Which gas do plants absorb from the atmosphere?": {
            "options": ["A. Oxygen", "B. Nitrogen", "C. Carbon Dioxide", "D. Helium"],
            "answer": "C"
        }
    }

    # Shuffle the questions for variety
    questions = list(quiz.keys())
    random.shuffle(questions)

    score = 0
    total_questions = len(questions)

    print("=== Welcome to the Quiz! ===")

    # Loop through questions
    for idx, question in enumerate(questions, start=1):
        print(f"Q{idx}: {question}")
        for option in quiz[question]["options"]:
            print(option)
        
        # Get answer from user
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        
        # Check correctness
        if answer == quiz[question]["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was {quiz[question]['answer']}.\n")

    # Final Results
    print("=== Quiz Finished! ===")
    print(f"Your score: {score}/{total_questions}")

    # Pass/fail system: at least 60% correct to pass
    percentage = (score / total_questions) * 100
    if percentage >= 60:
        print(f"You passed with {round(percentage,1)}%!\n")
    else:
        print(f"You failed with {round(percentage,1)}%. Better luck next time!\n")

if __name__ == "__main__":
    run_quiz()
