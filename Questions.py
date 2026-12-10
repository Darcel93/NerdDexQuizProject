import random
import Homepage
import Registration
quiz = {
    "What village is Gaara from?": {
        "Choices": ["A: Hidden Mist (Kirigakure)", "B: Hidden Leaf (Konohagakure)", "C: Hidden Cloud (Kumogakure)",
                    "D: Hidden Sand (Sunagakure)"],
        "Answer": "D"
    },
    "What is the name of Deku's Quirk?": {
        "Choices": ["A: All For One", "B: Explosion", "C: Full Cowl", "D: One For All"],
        "Answer": "D"
    },
    "Alphonse Elric's soul is bound to what?": {
        "Choices": ["A: A suit of armor", "B: A pocket watch", "C: A stuffed cat", "D: A philosopher's stone"],
        "Answer": "A"
    },
    "Saitama got his power from eating a mysterious fruit?": {
        "Choices": ["A: True", "B: False"],
        "Answer": "B"
    },
    "Frieren is a human who uses magic to slow her aging?": {
        "Choices": ["A: True", "B: False"],
        "Answer": "B"
    },
    "What is Goku's Saiyan birth name?": {
        "Choices": ["A: Raditz", "B: Tarble", "C: Bardock", "D: Kakarot"],
        "Answer": "D"
    },
    "Whose finger does Yuji Itadori swallow?": {
        "Choices": ["A: Jogo", "B: Ryomen Sukuna", "C: Mahito", "D: Satoru Gojo"],
        "Answer": "B"
    },
    "What is the name of Denji's chainsaw devil dog?": {
        "Choices": ["A: Pochita", "B: Meowy", "C: Beam", "D: Kon"],
        "Answer": "A"
    },
    "Which clan is Sasuke from?": {
        "Choices": ["A: Hyuga", "B: Uchiha", "C: Senju", "D: Uzumaki"],
        "Answer": "B"
    },
    "Vegeta calls himself the Prince of all Saiyans?": {
        "Choices": ["A: True", "B: False"],
        "Answer": "A"
    }
}



question_list  = list(quiz.keys())
random.shuffle(question_list)


def questions(user):
    correct = 0
    question_num = 1
    for q in question_list:
        print( f"Q{question_num}.")
        print(q)
        question_num += 1
        for choice in quiz[q]["Choices"]:
            print(choice)
        print()
        user_input = input("choose correct answer:  ").upper().strip()
        print()
        if user_input == quiz[q]["Answer"]:
            print("Correct!")
            print()
            correct += 1
        else:
          print("Oh Brother This Guy Stinks!")
          print()

    grade = (correct / len(quiz)) *100
    print()
    print("Final Score is:  " + f"{correct / len(quiz):.0%}")
    user.scores.append(grade)


def quiz_scores(user):
    if not user.scores:
        print("No scores have been recorded")
        return
    average_score = sum(user.scores) / len(user.scores)
    high_score = max(user.scores)
    print("Your Average Score is:  " + f"{average_score:.1f}%")
    print()
    print("Your High Score Is:  " + f"{high_score:.1f}%")




# questions()