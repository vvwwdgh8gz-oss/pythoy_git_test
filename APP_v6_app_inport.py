from APP_v6_app_question import Questions

question_prompts = [
    "What color are apples?\n(a) Red/Green\n(b) Purple\n(c) Orange\n\n",
    "What color are bananas?\n(a) Yellow\n(b) Blue\n(c) Pink\n\n",
    "What color are strawberries?\n(a) Yellow\n(b) Red\n(c) Pink\n\n",
]

questions = [
    Questions(question_prompts[0], "a"),
    Questions(question_prompts[1], "a"),
    Questions(question_prompts[2], "b"),

]

def run_test(questions):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print("You got " + str(score) + "/" + str(len(questions)) + " correct!")

run_test(questions)