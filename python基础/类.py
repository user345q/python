class person(object):#父类
    def __init__(self,name,age):#特殊方法
        self.__name=name#表示私有属性，类外访问不到
        self.age=age

    def printname(self):#共有方法，类内外、子类都可以访问
        print(self.name)
        print(self.age)

    def _printage1(self):#保护方法，类内、子类可以访问
        pass

    def __printage2(self):#私有方法，只有类内可以访问
        pass

    @property   #等效于get方法，为了外部直接使用名称调用属性，注解下的函数名应该直接使用属性名
    def name(self):
        return self.__name

    @name.setter    #get方法
    def name(self, value):
        self.__name=value

person1=person("chen",20)
person1.gender="male"#可以直接加属性
print("姓名为{0}，年龄为{1}，性别为{2}".format(person1.name,person1.age,person1.gender))
person1.name="zhang"
person.printname(person1)#对于类中的方法有两种调用方法：1.直接用类名调用，需要额外传递self参数
person1.printname()#2.用对象调用不需要穿self参数
"""
1.多态，继承父类时，可以在子类重写父类同名函数，可以用super.调用父类函数
2.多态核心思想就是地址晚绑定，在写函数时先写父类函数对象，这样传入参数时可以直接传递子类对象，调用子函数中的函数
"""