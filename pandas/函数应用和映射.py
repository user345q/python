import pandas as pd
import numpy as np

#numpy中数组适用的逐元素函数在pandas中依旧适用
da=pd.DataFrame(np.random.randn(3,4),index=['a','b','c'],columns=['one','two','three',"four"])
print(da)
print(da.abs())

#单独将函数作用于一行或一列,使用apply函数,apply语义为
f=lambda x:x.max()-x.min()#f是整个函数的别名
print(da.apply(lambda x:x.max()-x.min()))#这里既可以输入f，也可以输入整个lambda表达式
