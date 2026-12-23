# import builtins
# print(dir(builtins))

# def funa():
#     print("before")
#     raise Exception("自定义一个异常......")
#     print("after")
# funa()


# 需求：用户输入长度不足6位，抛出异常
# def login():
#     pwd = input("pls input your password: ")
#     if len(pwd) >=6:
#         return "Complete password type in."
#     else:
#         raise Exception("长度不如6位.")
# print(login())

# 模块导入方式：
# import 模块名
# from file import 模块名


# # 递归函数
# def add():
#     s = 0
#     for i in range(1,101):
#         s += i
#     return s
# print(add())

# def add(n):
#     if n == 1:
#         return 1
#     return n + add(n-1)
# print(add(5))

# # 斐波那契数列: 1 1 2 3 5 8 13 ...
# def funa(n):
#     if n <= 1:
#         return n
#     return funa(n-2) + funa(n-1)
# print(funa(1))      # return 1 = 1
# print(funa(2))      # funa(0) + funa(1) = 0 + 1 = 1
# print(funa(3))      # funa(1) + funa(2) = 1 + 1 = 2
# print(funa(4))      # funa(2) + funa(3) = 1 + 2 = 3
# print(funa(5))      # funa(3) + funa(4) = 2 + 3 = 5
# print(funa(6))

# # 闭包
# def outer():
#     n = 8
#     def inner():
#         print(n)
#     return inner
# outer()()
# print(outer())
#
# ot = outer()
# ot()

# def funa():
#     print(123)
# print(funa)
# print(funa())
#
# id(funa)
# id(funa())

# 装饰器（原理就是将已有函数send的函数名重新定义为新函数outer的闭包，新函数outer的参数为已有函数send）
def send():
    print("send a message.")

def send2():
    print("转账...")

def outer(fn):
    def inner():
        print("login")
        fn()
    return inner
@outer
def outer(fn):
    print("hello")
send()
# print(outer(send)())
# print("***********")
# print(outer(send))
# print("***********")
# outer(send)()
# print("***********")
# outer(send2)()
# print("***********")
