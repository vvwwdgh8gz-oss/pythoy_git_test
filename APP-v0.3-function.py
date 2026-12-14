def say_hello(name, age):
    print("Hello " + name + "!" "Your age is " + str(age))

say_hello("David", 32)
say_hello("Jessica", 27)
say_hello("John", 12)

def cube(number):
    return number * number * number
print(cube(3))

result = cube(2)
print(result)

is_male = False
if is_male:
    print("Male is True")
else:
    print("You are not male")

is_old = False
is_tall = False
if is_old or is_tall:
    print("old is True or tall is True")
else:
    print("old is False and tall is False")

is_girl = False
is_boy = True
if is_boy and is_girl:
    print("This is a gay")
elif is_boy and not(is_girl):
    print("I don't know what it is.")
else:
    print("This is a boy or a girl")


def max_num(num1, num2, num3):
    if num1 > num2 and num1 > num3:
        return num1
    elif num2 > num3 and num2 > num1:
        return num2
    else:
        return num3
num1 = input("Enter a number: ")
num2 = input("Enter another number: ")
num3 = input("Enter the third number: ")
print(max_num(num1, num2, num3))


i = 5
while i < 10:
    print(i)
    i += 1
print(i)
