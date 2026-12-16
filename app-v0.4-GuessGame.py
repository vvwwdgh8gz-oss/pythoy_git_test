secret_word = "david"
guess = ""
guess_count = 0
guess_limit = 3
out_of_guesses = False

while guess != secret_word and not(out_of_guesses):
    if guess_count < guess_limit:
        guess = input("Guess a letter: ")
        guess_count += 1
    else:
        out_of_guesses = True
    if guess == secret_word:
        print("You Win!")
    elif out_of_guesses:
        print("Out of Guesses! You Lose!")
    else:
        print("You Lose! Try another letter again.")


# for loop

for letter in "Tongji University":
    print(letter)

friends = ["David", "Tom", "Jessica"]
for names in friends:
    print(names)

print(len(friends))

for index in range(len(friends)):
    if friends[index] == "Tom":
        print("Tom")
    else:
        print("Jessica")
        break

print(range(6))

for index in range(5):
    if index == 0:
        print("David")
    elif index == 1:
        print("Jessica")
    elif index == 2:
        print("Tom")
        break

def raise_to_power(base_num, power_num):
    result = base_num ** power_num
    return result
print(raise_to_power(2, 3))

def raise_to_power(base_num, power_num):
    result = 1
    for i in range(power_num):
        result = result * base_num      #result *= base_num
    return result
print(raise_to_power(2, 3))


try:
    #value = 10 / 0
    number = int(input("Enter a number: "))
    print(number)
except ZeroDivisionError:
    print("Division by zero!")
except ValueError:
    print("Invalid input!")


# open file
employee_file = "employee.txt"
employee_file = open("employee.txt", "r")
#print(employee_file.readline())
#print(employee_file.readline())

print(employee_file.read())
employee_file.close()


# write a file
employee_file = open("employee.txt", "a")
employee_file.write("\nToby   -   HumanResources")
employee_file.close()
