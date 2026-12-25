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


# def outer(m):
#     n = 100                      # 补上 n，inner 就能捕获它
#     print("outer()函数中的赋值：", m)
#     def inner():
#         print("inner()函数中的赋值：", n)
#         return m + n
#     return inner
#
# ot = outer(3)
# print("************")
# print(ot)
# print("************")
# print(ot())
# print("************")
# outer(10)()
# print("************")
# print(outer(20)())

# # 装饰器（原理就是将已有函数send的函数名重新定义为新函数outer的闭包，新函数outer的参数为已有函数send）
# def send():
#     print("send a message.")
# # send()
# def send2():
#     print("转账...")
#
# def outer(fn):
#     def inner():
#         print("login")
#         fn()
#     return inner
# outer((send)())
# print("************")
# print(outer(send)())

# def outer(fn):
#     def inner():
#         print("login")
#         fn()
#     return inner
# @outer
# def send():
#     print("hello")
# send()
# print("************")
# @outer
# def send2():
#     print("哈哈哈")
# send2()

# print(outer(send)())
# print("***********")
# print(outer(send))
# print("***********")
# outer(send)()
# print("***********")
# outer(send2)()
# print("***********")

# # 装饰器典型用法
# def outer(fn):
#     def inner(name):
#         print(f"{name}是inner函数中的参数。")
#         print("hello world")
#         fn(name)
#     return inner
# @outer
# def func(name):
#     print("这是被装饰的函数！！！")
# func("hello")

# # 多个装饰器调用（离被装饰函数较近的装饰器先装饰，再在外层装饰较远的装饰器函数）
# # 第一个装饰器
# def decol1(fn):
#     def inner():
#         return "前面 +" + fn() + "+ 后面。"
#     return inner
# # 第二个装饰器
# def decol2(fn):
#     def inner():
#         return "很好 +" + fn() + "+ 不错！"
#     return inner
# # 被装饰的函数
# @decol1
# @decol2
# def test1():
#     return "。。。认真学习python基础。。。"
# print(test1())

# 类、方法
class WasherMachine:
    height = 800
    width = 600
    def wash(self):         # 实例方法
        print("方法是洗衣服。")
wa = WasherMachine()        # 实例化对象
wa.wash()
print(wa)
print(wa.height)
wa2 = WasherMachine()
print(wa2)
print(wa2.width)