import numpy as np
import pandas as pd

se=pd.Series([1,2,3],index=['a','f','c'])
print(se)
da=pd.DataFrame(np.arange(0,9).reshape(3,3),index=['a','f','c'],columns=['a','b','c'])

#1.重建索引--reindex
"""
   注：
    1.series可以使用列表直接复制
    2.dataframe必须使用reindex函数重建索引，且若索引与原先不一致，值会置空
"""

se.index=["ohio","utah","texas"]
print(se)
da=da.reindex(columns=["ohio","utah","texas"])#列标签为columns
print(da)

#2.轴向删除数据
"""
   注：
    1.series可以直接按行名称删除
    2.dataframe必须指明删除的是行还是列
    3.drop函数有axis属性，0是行，1是列，也可以直接使用columns代表列
"""
#se=se.drop("ohio")
#print(se)
#da=da.drop("ohio",axis=1)
#da=da.drop("texas",axis="columns")
#print(da)

#3.se与da的索引
"""
    1.使用类似数组的数字索引，支持冒号的切片操作
    2.使用行、列标记名称索引
    3.使用表达式进行判断并且复制
"""
print(se[:2])
print(se[["texas","utah"]])#注意双方括号，可以更改次序
da[da[:2]!=4]=4
print(da)

#索引拓展--loc和iloc
"""
    1.loc函数使用行名索引，iloc使用默认行号0123索引  
    2.行和列可同时选择，注意形式
    3.选中一行时-纵向排列，选中多行是-横向排列
    4.支持切片，支持表达式
"""
print(da.loc["a"])
print(da.iloc[0])
print(da.iloc[[1,0]])#注意这里选取两行传入的是列表类型，不能直接或以元祖形式传入
#print(da.iloc[[1,0],["utah","texas"]])#注意不能混合标签和数字传递
print(da.iloc[:2,2]>5)#注意切片操作出入的行号和列号不需要在分别套在大括号内
