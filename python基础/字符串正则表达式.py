#也就是字符串的模式匹配，模式是抽象的一般的，在字符串中查找是否含有给模式匹配的部分
'''
 . 匹配任意字符（除\n）
\w 匹配字母、数字、下划线
\W 匹配非字母、数字、下划线
\s 匹配任意空白字符
\S 匹配任意非空白字符
\d 匹配任意十进制数
？ 匹配前面的字符0次或1次
+  匹配前面的字符1次或多次
*  匹配前面的字符0次或多次
｛n｝匹配前面的字符n次
{n,}匹配前面的字符最少n次
{n,m}匹配前面的字符最小n次，最多m次

区间字[] 匹配[]中所指定的字符
[.?!]   匹配标点符号点、问号，感叹号
[0-9]   匹配0、1、2、3、4、5、6、7、8.9

排除字符^
[^0-9]  匹配不在[]中指定的字符

选择字符| 表示或
\d{18}|\d{15} 匹配15位身份证或18位身份证

转义字符\,同Python中的转义字符,
将\.作普通字符使用

Nu4e00-\u9fa5] 匹配任意一个汉字
分组(),改变限定符的作用
(six|four)th 匹配six或fourth
'''
import re
from re import search

pattern=".{2}\w{3}\s{1}\d"#\系列负责控制字符还是数字等，{}用来控制数量
pattern2="[w|\t]"#w或者\t都替换成
s="fwe23_\t3"
match=re.match(pattern,s)#匹配成功返回字符开始和结束位置，匹配失败返回none,只会从0开始查找
match2=re.search(pattern,s)#在整个字符串中查找，只会查找出第一个匹配的值
match3=re.findall(pattern,s)#可以查找全部
new=re.sub(pattern2,"xxx",s)#将模式中指定的字符替换
print(new)
print(match)
print(match2)
"""
print('匹配值的起始位置：',match.start())
print('匹配值的结束位置：',match.end())
print("匹配区间的位置元素",match.span())
print('待匹配的字符串：',match.string)
print('匹配的数据：',match.group())
"""

print('匹配值的起始位置:',match.start())
print('匹配值的结束位置:',match.end())
print('匹配区间的位置元素:',match.span())
print('待匹配的字符串:',match.string)
print('匹配的数据:',match.group())


