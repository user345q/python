import random
e={20,30,30,50}#集合无序且元素间不等
print(e)

e.add(40)
e.remove(50)
print(e)

#字典生成式
print({random.randint(10,100) for i in range(1,10) })

