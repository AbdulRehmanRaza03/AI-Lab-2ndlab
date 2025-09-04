import random

def get_answer(num):
    if num % 3 == 0 and num % 5 == 0:
        return "fizzbuzz"
    elif num % 3 == 0:
        return "fizz"
    elif num % 5 == 0:
        return "buzz"
    else:
        return "Number"

def play():
    backend = 0 
    score=0
    prev_no=0
    while True:
        no=random.randint(1, 50)
        backend = prev_no+ no
        print("The random number is :", no)
        guess = input("Your guess (fizz/buzz/fizzbuzz/Number): ").strip()
        # print("The random number is :", no)
        correct = get_answer(backend)
        if guess.lower() == correct.lower():
            print("Correct!")
            score += 1
            prev_no = no
        else:
            print("The correct answer is : ", correct)
            print("And your hidden number is :", backend)
            cont = input("Would you like to continue (yes/no): ").strip().lower()
            if cont != "yes":
                print("Your final score is:", score)
                score = 0
                backend = 0
                prev_no = 0
                break
    print("Your final score is:", score)

    
play()


























