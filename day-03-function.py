# 定义函数
# def login():
#     print("This is login function")
# login()

# def say_hello():
#     print("hello world!")
# say_hello()

# def buy():
#     return "一桶水果茶", 20
#     print(456)          # 不会被执行
# print(buy())

# def add(a,b):
#     a = 2
#     b = 3
#     return a + b
# print(add(1,2))

# def add(a,b):
#     a = 3
#     b = 5
#     print(a + b)
# add(1,2)

# 行参、实参
# def add(a,b):
#     return a+b
# print(add(4,6))

# 必备参数
# def funa(name,age,sex):
#     print("姓名：", name)
#     print("Age：", age)
#     print("性别：", sex)
# funa("小敏",27,"女")

# # 默认参数
# def funb(a = 2):
#     print(a)
# funb()
# funb(a=10)
#
# def funb(b,c=3):
#     print(b,c)
# funb(b=2,c=3)
# funb(b=4)

# # 可变参数
# def func(*args):
#     print(args)
#     print(type(args))
# func(6)
# func((1,2,3,4,5,6,7,8,9))
# func(("海绵宝宝","章鱼哥哥","警察叔叔"))

# # 函数嵌套
# def study():
#     print("study python.")
# def course():
#     study()
#     print("course python.")
# course()

# # 函数嵌套定义
# def study():
#     print("study python in China.")
#     def course():
#         print("hard working.")
#     course()
# study()

# # 作用于：函数生效的范围（全局变量、局部变量）
# a = 100     # 全局变量
# def test():
#     print(a)
# test()
# print("调用函数2前，a的值：", a)
# def test2():
#     a = 1200        # 局部变量，可以通过global关键字申明为全局变量
#     print(a)
# test2()
# print("调用函数2后，a的值：", a)

# # lambda函数
# fund = lambda a, b, c=3: a+b+c
# print(fund(1,2))
# print(fund(1,2,5))

# comp = lambda a, b: "a比b小" if a < b else "a大于b"
# print(comp(8,6))

# print(abs(-12))
# print(sum([1,2.0,3]))       # 列表list
# print(min({3,6,9}))         # 集合set
# print(max((3,6,9)))         # 元组tuple

li = [1,2,3,4,5]
li2 = ['a','b','c','d']
print((zip(str(li),li2)))
for i in zip(li,li2):
    print(i)
    print(type(i))