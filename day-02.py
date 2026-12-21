# age = 17
# if age >= 18:
#     print("You are old enough to vote.")
# else:
#     print("You are not old enough to vote.")

# score = input("请输入成绩: ")
# if score == '100':
#     print(score, "你真棒！")
# else:
#     print(score, "还需要继续加油哦！！！")

# ticket = input("请确认是否有车票：")
# temp = float(input("请输入体温: "))
# if ticket == "有" or ticket == "是" or ticket == "yes":
#     if 36.0 <= temp <= 37.5:
#         print("可以正常进站！")
#     else:
#         print("体温异常，启动隔离措施！！！")
# else:
#     print("没票请补票。")

# i = 1
# while i <= 9:
#     print(i)
#     i += 2

# i = 1
# s = 0
# while i <= 100:
#     i += 1
#     s += i
# print(s)

# for i in range(1, 6):
#     print(i)

# s = 0
# for i in range(1,5):
#     s += i
#     # print("计算结果： ", s)
# print("计算结果： ", s)

# i = 1
# while i <= 5:
#     print(f"小红在吃第{i}个苹果。")
#     if i == 3:
#         print("小红吃饱了！")
#         break
#     i += 1

# li = [1, 2, 3, 'stringZi', 4, 5]
# print(li, type(li))
# print(li[0], type(li[0]))
# print(li[1], type(li[1]))
# print(li[0:2], type(li[0:2]))
#
# li.append("four")
# print(li, type(li))
#
# li.insert(3, "five")
# print(li, type(li))
#
# li[2] = "three"
# print(li, type(li))
#
# del li[4]
# print(li, type(li))
#
# li.pop()
# print(li, type(li))

# 元组，函数的参数和返回值；格式化输出后面的（）本质上就是一个元组；数据不可以被修改时使用元组；
# tup = (1,2,3,4,5)
# # tup = (1)
# # tup = (1,)
# print(tup, type(tup))
# print(tup.index(3))
# print(len(tup))


# 集合set，无序的，唯一的
s1 = {1,2,3,4,5,6,7,8,9}
print(s1, type(s1))

s2 = {}
print(s2, type(s2))

s3 = set()
print(s3, type(s3))

s1.add(7)           # 唯一性
print(s1, type(s1))
s1.add(10)
print(s1, type(s1))

