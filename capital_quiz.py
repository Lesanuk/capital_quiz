questions = (
    "What is the capital of Norway?: ",
    "What is the capital of Iran?: ",
    "What is the capital of Pakistan?: ",
    "What is the capital of Italy?: ",
    "What is the capital of Greece?: ",
    "What is the capital of Turkey?: ",
    "What is the capital of Germany?: ",
    "What is the capital of Canada?: ",
    "What is the capital of Australia?: ",
    "What is the capital of Brazil?: ",
    "What is the capital of South Korea?: ",
    "What is the capital of Egypt?: ",
    "What is the capital of Argentina?: ",
    "What is the capital of Sweden?: ",
    "What is the capital of India?: "
)

options = (
    ("A. Oslo", "B. Stockholm", "C. Copenhagen", "D. Helsinki"),
    ("A. Shiraz", "B. Isfahan", "C. Tehran", "D. Mashhad"),
    ("A. Peshawar", "B. Karachi", "C. Lahore", "D. Islamabad"),
    ("A. Milan", "B. Rome", "C. Naples", "D. Venice"),
    ("A. Athens", "B. Thessaloniki", "C. Patras", "D. Crete"),
    ("A. Istanbul", "B. Ankara", "C. Izmir", "D. Bursa"),
    ("A. Munich", "B. Hamburg", "C. Berlin", "D. Frankfurt"),
    ("A. Toronto", "B. Vancouver", "C. Montreal", "D. Ottawa"),
    ("A. Sydney", "B. Melbourne", "C. Canberra", "D. Perth"),
    ("A. Rio de Janeiro", "B. Brasília", "C. São Paulo", "D. Salvador"),
    ("A. Busan", "B. Incheon", "C. Daegu", "D. Seoul"),
    ("A. Alexandria", "B. Giza", "C. Cairo", "D. Luxor"),
    ("A. Córdoba", "B. Rosario", "C. Mendoza", "D. Buenos Aires"),
    ("A. Stockholm", "B. Gothenburg", "C. Malmö", "D. Uppsala"),
    ("A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai")
)

answers = (
    "A",  # Norway
    "C",  # Iran
    "D",  # Pakistan
    "B",  # Italy
    "A",  # Greece
    "B",  # Turkey
    "C",  # Germany
    "D",  # Canada
    "C",  # Australia
    "B",  # Brazil
    "D",  # South Korea
    "C",  # Egypt
    "D",  # Argentina
    "A",  # Sweden
    "B"   # India
)
guesses = []
score = 0
question_num = 0


print("Welcome to the capital quiz! Let's see how many capitals you know.")
for question in questions:
    print("-----------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, or D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print(f"{answers[question_num]} is the correct answer.") # to show the correct answer after each question
    question_num += 1 # inside the loop to increase the question number for each question
    

print("-----------------------------")
print("      RESULTS      ")
print("-----------------------------")

print("Answers: ", end="")
for answer in answers:
    print(answer, end=" ") # end equals the symbol to separate the items instead of a new line
print() # gives some space after the for loop

print("Guesses: ", end="")
for guess in guesses:   
    print(guess, end=" ") # end equals the symbol to separate the items instead of a new line
print() # gives some space after the for loop

score = int(score / len(questions) * 100) # to convert the score to percentage
print(f"Your score is: {score}%")