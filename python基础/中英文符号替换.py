import re
inputt=""
inputtext=""
while(inputt!="end"):
    inputt=input("")
    inputtext+=inputt
    inputtext += "\n"
print(inputtext)
pattern1="（"
pattern2="）"
pattern3="“"
pattern4="”"
pattern5="："
pattern6="，"
new1=re.sub(pattern1,"(",inputtext)
new2=re.sub(pattern2,")",new1)
new3=re.sub(pattern3,"\"",new2)
new4=re.sub(pattern4,"\"",new3)
new5=re.sub(pattern5,":",new4)
new6=re.sub(pattern6,",",new5)
print(new6)

