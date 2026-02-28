import numpy as np

#ndarray可以方便的对数组元素进行计算,nd数组元素必须具有同质性

#ndarray的初始化
L=[10,20,30,40,50]
lt=[[10,20,3],[29,4589,20]]
nd1=np.array(L)#方便的对nd数组和列表、数组进行转换
nd2=np.array(lt)
nd3=np.array([10,20,30,40,50,20],dtype=float)
print(nd2)
#标值化计算
print(L*10)#输出数组的10个复制
print(nd1*10)#输出数组元素的十倍
print(nd2*nd2)
print(nd3**0.5)#幂运算
print(nd3>nd3)
#ndarray的属性
print(nd2.shape)#纬度属性，既可以输出，也可以传入
print(nd1.ndim)#纬度的数字属性，如二维，三维
np.zeros((2,3))#全0数组，又通过出入元祖（2，3）确定为两行三列
#ndarray的相关函数,只有函数才可以使用shape元祖传入维度
np.ones((2,3))#全1数组
np.zeros(2)
np.arange(1,25)#生成数字为1-25的nd数组
print(np.arange(1,25))
