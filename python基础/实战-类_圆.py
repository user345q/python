"""
实战一：定义一个圆的类计算面积和周长
需求：定义一个圆类—Circle，提供一个属性r（半径），提供两个方法：
计算圆的面积get_area（self）和计算圆的周长get_perimeter（self），通过两个方法计算圆的周长和面积并且对计算结果进行
输出，最后从键盘录入半径，创建圆类的对象，并调用计算面积和周长的方法输出面积和周长
"""
import math


class Circle:
    def __init__(self,radius):
        self.radius = radius
    def get_area(self):
        return math.pi * self.radius * self.radius
    def get_perimeter(self):
        return math.pi * self.radius * 2

c1=Circle(eval(input("")))
print(c1.get_area())
print(c1.get_perimeter())