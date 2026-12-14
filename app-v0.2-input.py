name = input("Enter your name: ")
age = input("Enter your age: ")
print("Your name is", name, "!")
print("Your are", age, "years old.")

num1 = int(input("Enter a num1: "))
num2 = int(input("Enter another num2: "))
result = num1 + num2    # 3 + 5
print(result)           # result = 8

num3 = input("Enter a num3: ")
num4 = input("Enter another num4: ")
result = num3 + num4
print(result)           # result = 35       python treate the numbers as string by default

num5 = input("Enter a num5: ")
num6 = input("Enter another num6: ")
result = int(num5) + int(num6)
print(result)

num7 = input("Enter a num7: ")
num8 = input("Enter another num8: ")
result = float(num7) + float(num8)
print(result)
print(round(result, 2))     # 输出 15.3

friends = ["David", "Stephen", "Jessica"]
print(friends)
print(friends[1])       # print(friends[-2])
print(friends[-2])

friends[1] = "Mike"
print(friends[1])

print(friends[1:])

