#与series不同的是，dataframe可以有多个属性列，且每个列有自己的名字，可以看作列索引
import pandas as pd
import numpy as np

#df的创建
df = pd.DataFrame({'a':[1,2,3],'b':[4,5,6],'c':[7,8,9]})#注意形式
df2=pd.DataFrame(np.arange(0,9).reshape(3,3),index=[0,1,2],columns=['a','b','c'])#数据、索引分开传递
print(df)

#df的索引，返回的是series对象
print(df.a)#直接.列名调用,不需要双引号
print(df["b"])#字典式调用，不能用列表式调用
print(df.loc[1])#行名调用

#df的修改
df["a"]=2#列引用修改
se1=pd.Series([4,7,8],name="d")#可以插入df没有的属性列
se2=pd.Series([4,8],name="c",index=[0,1])#  可以部分插入，没有的行不会保留原值，值为空
df["d"]=se1
df["c"]=se2
print(df)

