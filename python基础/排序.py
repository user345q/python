#key值的用法是，将lst中每一个元素作为key等号后面函数参数，然后根据所有返回值排序，sort是
#列表类型的独有方法，元祖和字典等没有这个方法，只能用sorted函数
s="djfhscjiuiejrhefhshshshdff"
d=set(s)
print(d)
lst=list(d)
lst.sort(key=s.index)#利用s字符串的顺序排序，返回值为none
print(lst)