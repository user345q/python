#1.主要是完成 x if condition else y 的数组化版本
#2.组成部分为作为condition的布尔型数组和两个数组或标亮
#3.多维数组不能直接作为where中的后两个参数
import numpy as np

arr=np.random.randn(5)
print(arr)
arr_con=[arr>0]
print(arr_con)
arr_1=np.ones(5)
arr_0=np.zeros(5)
arr_result=np.where(arr_con,arr_1,arr_0)
print(arr_result)