question = (("What is the capital of France? "),
             ("What is the largest planet in our solar system? "), 
             ("What is the chemical symbol for water? "),
               ("Who wrote the play 'Romeo and Juliet'? "), 
               ("What is the smallest prime number? "))

options = (("A) Paris", "B) London", "C) Berlin", "D) Madrid"),
           ("A) Earth", "B) Mars", "C) Jupiter", "D) Saturn"),
           ("A) H2SO4", "B) H2O", "C) O2", "D) NaCl"),
           ("A) William Shakespeare", "B) Charles Dickens", "C) Jane Austen", "D) Mark Twain"),
           ("A) 0", "B) 5", "C) 1", "D) 2"))

answers = ("A", "C", "B", "A", "D")

attempts = []
score = 0
question_number = 0

for q in question:
    print("-------------------------------")
    print(q)
    for option in options[question_number]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()
    attempts.append(user_answer)

    if user_answer == answers[question_number]:
     score += 1
     print("Correct!")
    else:
     print(f"Wrong! The correct answer is {answers[question_number]}.")
    question_number += 1
    
