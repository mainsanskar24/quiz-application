import random


def display_question(questions):
    score = 0
    for i, question in enumerate(questions, start=1):
        print(f"\nQuestion {i}: {question['Question']}")
        random.shuffle(question['Options'])
        for j, option in enumerate(question['Options'], start=1):
            print(f"{j}. {option}")
        user_answer = get_answer()
        score = check_answer(user_answer, question, score)
    return score

def get_answer():
    while True:
        try:
            user_answer = int(input("Enter your answer : "))
        except ValueError:
            print("The answer should be the option number only i.e 1 , 2 , 3 , 4")
            continue
        if 1 <= user_answer <= 4:
            return user_answer
        else:
            print("The answer should be within 1 to 4 only")
            
def check_answer(user_answer, question, score):
    selected_answer = question["Options"][user_answer - 1]
    if selected_answer == question['Answer']:
        print("Your answer is correct")
        score += 1
        print("-" * 50)
        return score
    
    print("Your answer is wrong")
    print(f"The correct answer is : {question['Answer']}")
    print("-" * 50)
    return score

def display_final_res(score, total_questions):
    print("\nQuiz Completed")
    print(f"Your score is : {score}/{total_questions}")
    if total_questions == 0:
        print("No questions available.")
        return

    percentage_scored = (score/total_questions) * 100
    print(f"Percentage : {percentage_scored:.2f}%")
    print(f"Questions answered correctly : {score}")
    print(f"Questions answered incorrectly : {total_questions-score}")
    if percentage_scored >= 80:
        print("Performance: Excellent!")
    elif percentage_scored >= 60:
        print("Performance: Good!")
    elif percentage_scored >= 40:
        print("Performance: Average")
    else:
        print("Performance: Needs Improvement")
    print("-" * 50)

questions=[ 
    {
        "Question":"What is the capital of France?",
        "Options":["London", "Paris", "Berlin", "Madrid"],
        "Answer":"Paris"
    },

    {
        "Question":"What is the capital of Japan?", 
        "Options":["Seoul", "Beijing", "Tokyo", "Bangkok"], 
        "Answer":"Tokyo" 
    },
    {
        "Question":"What is the capital of Italy?",
        "Options":["Madrid", "Rome", "Athens", "Lisbon"],
        "Answer":"Rome" 
    },
    { 
        "Question":"What is the capital of Canada?",
        "Options":["Toronto", "Vancouver", "Ottawa", "Montreal"],
        "Answer":"Ottawa"
    },
    {
        "Question":"What is the capital of Australia?",
        "Options":["Sydney", "Melbourne", "Canberra", "Brisbane"],
        "Answer":"Canberra"
    }
]
while True:
    random.shuffle(questions)
    score = display_question(questions)
    display_final_res(score, len(questions))
    choice = input("\nDo you want to play again? (Yes/No): ").strip()
    if choice.lower() != "yes":
        break
    else:
        print("\nGame Restart!!")
    

