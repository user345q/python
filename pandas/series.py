import pandas as pd


#2.series长度一旦创建就固定

#series的创建
d={"john":1,"mbry":2,"maly":3}

data=pd.Series([1,2,3,4,5],index=['a','f','c','d','e'])#直接创建
data2=pd.Series(d)
print(data2)
print(data)
print(data.index)
print(data.values)

#series的修改
data.index=["a","b","c","d","e"]#通过列表给索引赋值
print(data)

#series的排序
data.index=["a","f","c","g","e"]#通过更改索引，按照自己想要的顺序排序,传入不存在的索引时，值为na
print(data)

#series的索引
print(data[["c","a"]])#与字典不同的是，可以用列表索引,也可以交换次序
#print(data[["a","b","f"]]) 索引不存在的键会报错

#表和index的name属性
data.name="John"#该数据结构和索引都有name属性
data.index.name="lihua"
print(data)
