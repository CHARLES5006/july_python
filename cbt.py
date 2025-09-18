# This Python script implements a simple Computer Based Test (CBT) application.
# It presents a series of multiple-choice questions, collects user answers,
# and then provides a score and a marking guide.

# The main CBT logic is now directly within the script's execution block,

if __name__ == "__main__":
    print("Welcome to the Python Fundamentals CBT!")
    print("Answer the following multiple-choice questions by typing the letter (a, b, c, or d).\n")

    # Define the questions, options, and correct answers.
    # Each question is a dictionary with 'question', 'options', and 'answer'.
    questions = [
        {
            "question": "1. Which of the following is used to define a block of code in Python?",
            "options": {
                "a": "Parentheses",
                "b": "Indentation",
                "c": "Curly Brackets",
                "d": "Quotation Marks"
            },
            "answer": "b"
        },
        {
            "question": "2. What is the correct way to create a list in Python?",
            "options": {
                "a": "my_list = {}",
                "b": "my_list = ()",
                "c": "my_list = []",
                "d": "my_list = <>"
            },
            "answer": "c"
        },
        {
            "question": "3. Which keyword is used to start a for loop in Python?",
            "options": {
                "a": "loop",
                "b": "for",
                "c": "while",
                "d": "iterate"
            },
            "answer": "b"
        },
        {
            "question": "4. What is the output of 'Hello'.upper()?",
            "options": {
                "a": "hello",
                "b": "HELLO",
                "c": "Hello",
                "d": "Error"
            },
            "answer": "b"
        },
        {
            "question": "5. How do you get the length of a string named 'text'?",
            "options": {
                "a": "text.length()",
                "b": "len(text)",
                "c": "text.size()",
                "d": "length(text)"
            },
            "answer": "b"
        }
    ]

    user_answers = [] # To store the user's responses
    score = 0         # To keep track of the correct answers

    # Loop through each question, display it, and get the user's answer
    for i, q_data in enumerate(questions):
        print(q_data["question"])
        for option_key, option_value in q_data["options"].items():
            print(f"  {option_key}. {option_value}")

        # Input validation loop to ensure a valid option (a, b, c, d) is entered
        while True:
            answer = input("Your answer: ").strip().lower()
            if answer in q_data["options"]:
                user_answers.append(answer)
                break
            else:
                print("Invalid input. Please enter 'a', 'b', 'c', or 'd'.")
        print("-" * 30) # Separator for readability

    # Mark the test and calculate the score
    print("\n--- CBT Results ---")
    print("Calculating your score...\n")

    # Marking Guide:
    # This section compares user answers with the correct answers and calculates the score.
    # It also provides feedback on each question.
    marking_guide = [] # To store detailed marking feedback

    for i, q_data in enumerate(questions):
        correct_answer = q_data["answer"]
        user_answer = user_answers[i]
        question_number = i + 1
        is_correct = (user_answer == correct_answer)

        if is_correct:
            score += 1
            feedback = "Correct!"
        else:
            feedback = f"Incorrect. The correct answer was '{correct_answer.upper()}'."

        marking_guide.append({
            "question_number": question_number,
            "your_answer": user_answer.upper(),
            "correct_answer": correct_answer.upper(),
            "feedback": feedback
        })

    # Display the score
    total_questions = len(questions)
    print(f"You answered {score} out of {total_questions} questions correctly.")
    print(f"Your score: {score}/{total_questions}\n")

    # Display the detailed marking guide
    print("--- Detailed Marking Guide ---")
    for item in marking_guide:
        print(f"Question {item['question_number']}:")
        print(f"  Your Answer: {item['your_answer']}")
        print(f"  Correct Answer: {item['correct_answer']}")
        print(f"  Feedback: {item['feedback']}")
        print("-" * 20)
