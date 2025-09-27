"""
quiz_game.py

Description:
This Python script implements a terminal-based quiz game. 
The game asks multiple-choice questions and checks the player's answers.
At the end, it displays the total score.

Usage:
1. Run the script in a Python environment.
2. Answer the questions by typing the option letter (a, b, c, or d).
3. The program will inform you if your answer is correct and keep track of your score.
4. At the end, your total score will be displayed.

Example:
$ python quiz_game.py
Question 1: What is the capital of France?
a) Berlin
b) Madrid
c) Paris
d) Rome
Your answer: c
Correct!
Your total score: 1/1
"""

def run_quiz():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["a) Berlin", "b) Madrid", "c) Paris", "d) Rome"],
            "answer": "c"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["a) Earth", "b) Mars", "c) Jupiter", "d) Venus"],
            "answer": "b"
        },
        {
            "question": "What is the largest mammal?",
            "options": ["a) Elephant", "b) Blue Whale", "c) Giraffe", "d) Hippo"],
            "answer": "b"
        }
    ]

    score = 0
    for idx, q in enumerate(questions, start=1):
        print(f"\nQuestion {idx}: {q['question']}")
        for option in q["options"]:
            print(option)
        answer = input("Your answer: ").lower()
        if answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is {q['answer']}")

    print(f"\nYour total score: {score}/{len(questions)}")

if __name__ == "__main__":
    run_quiz()
