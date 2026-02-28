
"""
warning1:用变量直接接收input的值，系统会认为是字符（因为input语句返回值是有双引号的），所以应该在前面加eval或者强制类型转换一下
warning:异常判断是顺序执行的，应该将大范围的异常抛出类后置
"""

try:
    print("请输入第一个除数")
    num1=eval(input(""))
    print("请输入第二个除数")
    num2=eval(input(""))
    endl=num1/num2

except ZeroDivisionError:
    print("除数为0")
except ValueError:
    print("输入类型不对，应输入数字")
except TypeError:
    print("类型错误")
except Exception:
    print("未知异常")
else:
    print("除法结果为:", endl)
finally:
    print("程序执行结束")

#自定义异常处理
try:
    sex=input("请输入您的性别：")
    if sex=="男" or "女" :
        raise Exception("性别只能为男或女")
except Exception as e:
    print(e)
else:
    print("<UNK>")
finally:
    print("<UNK>")