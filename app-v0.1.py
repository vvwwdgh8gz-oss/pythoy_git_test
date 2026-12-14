character_name = "Jessica"      # Variables
character_age = "32"

print(" There is a man named " + character_name + ".")      # String Operation
print(" He is " + character_age +" years old.")

character_name = "David"
print(" He is really like the name " + character_name + ".")
print(" Bue didn't like being " + character_age + ".")


print("Tongji\nUniversity")
print("Tongji\"University")

university_name = "Donghua"
print(university_name)
print(university_name + " is a wonderful university.")
print(university_name.lower())
print(university_name.upper())
print(university_name.upper().isupper())
print(len(university_name))
print(university_name[0])
print(university_name[-1])
print(university_name.index("a"))
print(university_name.count("a"))
print(university_name.replace("Dong","Zhong"))

# Numbers operation
print(3 + 4)
print(3 * 2 + 2)
print(4 * (3 + 2))
print(10 % 3)
print(10 / 3)

my_num = 7
print(my_num)
#print(my_num + " is my favorite number")       # 数字和字符串不能连接，需要将数字转成字符串
print(str(my_num) + " is my favorite number")

my_num = -5
print(abs(my_num))      # 绝对值

print(pow(3,2))

print(min(4,-12))
print(max(4,12))

from math import *
print(sqrt(36))