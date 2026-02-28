import numpy as np
import pandas as pd

#1.不同series之间
se1=pd.Series([1,2,3],index=['a','b','c'])
se2=pd.Series([4,5,6],index=['a','b','c'])
se3=pd.Series([4,7,6],index=['a','d','c'])
print(se1+se2)#索引完全相同直接相加
print(se3+se2)#索引不完全相同时，未匹配的索引都置为nan
#使用填充值
print(se2.add(se3,fill_value=0))#将未匹配的所有属性都置为0，不仅仅是将自己未拥有的属性置0

#2.dataframe和series之间操作
da=pd.DataFrame(np.arange(0,9).reshape((3,3)),index=['a','b','c'],columns=['one','two','three'])
se4=da.loc['a']
print(se4+da)#每行都加da的每一行se4
se4=se4.reindex(['one',"two",'d'])
print(se4+da)#引入缺值
se5=da['one']
print(da.add(se5,axis=0))#以列作为扩散，注意轴=0

