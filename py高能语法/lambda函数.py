import numpy as np
da=np.array([1,4,3])
f = lambda x:x.max()-x.min()
print(f(da))
#lambda函数可以由3部分组成
#1.左值部分，是整个函数表达式的别名，与右值同义
#2.冒号之前为形式参数，也就是传入值
#3.冒号之后为函数体，同时也是返回值