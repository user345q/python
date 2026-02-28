from unittest import case
print("请输入")
data = eval(input(""))#input输入数据用变量接收时会自动加引号，所以要加eval去引号
match data:
    case [10,20] :
        print(10)
    case {10:20} :#模式匹配
        print(20)