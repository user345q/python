from logging import exception
try:
    sum=0
    lst=eval(input(''))
    if type(lst)!=list:
        raise Exception('只能输入列表类型')
    maxindex=lst.index(max(lst))
    for i in range(len(lst)):
        if i!=maxindex:
            sum+=lst[i]
    if sum<=max(lst):
        raise Exception('不能构成三角形')
except Exception as e:
    print(e)