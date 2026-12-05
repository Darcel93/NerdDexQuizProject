import random
import Homepage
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

# Created interconnected dependency to another function
# No need to return homepage
# The score should be returned instead because that will then be assigned to the current user
def questions():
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

    grade = (correct / len(quiz)) *100 # You have grade here but you are not using it

    print()
    print("Final Score is:  " + f"{correct / len(quiz):.0%}")
    return Homepage.profile_menu_select()

# questions()