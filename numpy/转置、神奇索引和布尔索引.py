import numpy as np
#两者都是返回的数组的复制，修改不会影响原数组
    #布尔索引
#1.所谓布尔索引就是给一串与数组长度相当的由布尔值组成的数组，然后输出为true的元素
#2.同时可以用数组名==值来构造布尔数组
name=np.array(["bob","silly","john","sink","butcher"])
data=np.random.randn(5,4)
print(name)
print(data)
print(data[name=="bob"])

    #神奇索引
#1.以数组形式作为索引，数组的每个元素就是一个行号
#2.以二维数组作为索引，索引的结果是第一维数组索引的结果进行二次索引
nda=np.arange(32).reshape(8,4)
print(nda)
print(nda[[2,4,5,7],[2,3,3,1]])#序号从0开始

    #转置
#1.通过.t方法转置，也就是矩阵转置
#2.通过元祖转置，.transpose方法，交换的两个坐标轴转置
print(nda.T)
nda1=nda.reshape(2,4,4)
print(nda1.transpose(0,2,1))