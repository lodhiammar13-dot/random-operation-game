import random

print("Here you enter any sign and a 2 random numbers are genrated and you have to find the answer for eg:'random_num your_sign random_num = ?'")
sign = input("Enter a sign(+, -, x, /): ")
while True:
    if sign not in ["+", "-", "x", "/"]:
        print("Invalid sign")
    else:
        score = 10
        num1 = random.randint(1, 100)

        num2 = random.randint(1, 100)
        try:
            if sign == "+":
                user = input(f"what is {num1} + {num2}: ")
                if user == str(num1 + num2):
                    print("correct!")
                    score += 30
                    f = open("score.txt", "a")
                    f.write(f"{score}\n")
                    f.close()
                    print(f"Your score is {score} !?????")
                    break
                else:
                    option = input("Incorrect! do you want to play again(y/n): ").lower()
                    score -= 1
                    if option == "n":
                        print(f"OK have a great day your score is {score} !?????")
                        break
                    elif score == 0:
                        print(f"Sorry your score is 0 and the answer was {num1 + num2}")
                    else:
                        continue
            elif sign == "-":
                user = input(f"what is {num1} - {num2}: ")
                if user == str(num1 - num2):
                    print("correct!")
                    score += 30
                    f = open("score.txt", "a")
                    f.write(f"{score}\n")
                    f.close()
                    print(f"Your score is {score} !?????")
                    break
                else:
                    option = input("Incorrect! do you want to play again(y/n): ").lower()
                    score -= 1
                    if option == "n":
                        print(f"OK have a great day your score is {score} !?????")
                        break
                    elif score == 0:
                        print(f"Sorry your score is 0 and the answer was {num1 - num2}")
                    else:
                        continue
            elif sign == "x":
                user = input(f"what is {num1} x {num2}: ")
                if user == str(num1 * num2):
                    print("correct!")
                    score += 30
                    f = open("score.txt", "a")
                    f.write(f"{score}\n")
                    f.close()
                    print(f"Your score is {score} !?????")
                    break
                else:
                    option = input("Incorrect! do you want to play again(y/n): ").lower()
                    score -= 1
                    if option == "n":
                        print(f"OK have a great day your score is {score} !?????")
                        break
                    elif score == 0:
                        print(f"Sorry your score is 0 and the answer was {num1 * num2}")
                    else:
                        continue
            elif sign == "/":
                user = input(f"what is {num1} / {num2}: ")
                if user == float(num1 / num2):
                    print("correct!")
                    score += 1
                    f = open("score.txt", "a")
                    f.write(f"{score}\n")
                    f.close()
                    print(f"Your score is {score} !?????")
                    break
                else:
                    option = input("Incorrect! do you want to play again(y/n): ").lower()
                    score -= 1
                    if option == "n":
                        print(f"OK have a great day your score is {score} !?????")
                        break
                    elif score == 0:
                        print(f"Sorry your score is 0 and the answer was {num1 / num2}")
                    else:
                        continue
        except ValueError:
            print("Invalid input! Please enter a number.")
