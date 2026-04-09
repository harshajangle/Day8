# import re
# count=0
# pattern=re.compile("function")
# matcher=pattern.finditer("The sky is blue and the sky is clear, and the wind is soft and the wind is cool.")
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("the number of occurences:",count)

# import re
# count=0
# matcher=re.finditer("Hi","HiHiHiHiHi")
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("the number of occurences:",count)


# import re
# obj=input("enter any character")
# objmatch=re.finditer(obj,"a7b @k9z")
# for match in objmatch:
#     print(match.start(),"...",match.end(),"...",match.group())

# import re
# a=input("enter string to perform match operation:")
# mtch=re.match(a,"python is very importent language")
# print(mtch)
# if mtch!=None:
#   print("match found at begining level")
#   print(mtch.start(),"",mtch.end())
# else:
#     print("there is no matching at begning lavel")
     
    
# import re
# a=input("enter string to perform match operation:")
# mtch=re.fullmatch(a,"pythonisvery")
# print(mtch)
# if mtch!=None:
#   print("match found at begining level")
#   print(mtch.start(),"",mtch.end())
# else:
#     print("there is no matching at begning lavel")
     

# import re
# a=input("enter string to perform match operation:")
# mtch=re.search(a,"python ss dynamic lannn")
# print(mtch)
# if mtch!=None:
#   print(mtch.start(),"",mtch.end(),"",mtch.group())
# else:
#     print("there is no matching anywhere")

# import re
# a=input("enter string to perform match operation:")
# f=open("paragraph.py","r")
# c=f.read()
# mtch=re.search(a,c)
# print(mtch)
# if mtch!=None:
#   print(mtch.start(),"",mtch.end())
# else:
#     print("there is no matching anywhere")
    
##findall()
# import re
# mtch=re.findall('[0-9]',"abch3hdh5bk7ZQ$&")
# print(mtch)

# # sub()
# import re
# obj=re.sub('[a-zA-Z]','*','2345 ABCD Fabc deff')
# print(obj)

##subn()
# import re
# obj=re.subn('[0-9]','@','ab3gd6nk17')
# print(obj)
# print("The string is=",obj[0])
# print("The number of replacement is=",obj[1])


##WAP to check the valid mobile number
# import re
# mo=input("enter mobile number:")
# obj=re.fullmatch("[0-5]\d{9}",mo)
# if obj!=None:
#     print("valid mobile no")
# else:
#     print("invalid mobile no") 

# import re

# s= input("Enter Mail id: ")
# m= re.fullmatch("\w[a-zA-z0-9_.]*@gmail[.]com", s)   # only digits allowed

# if m!= None:
#     print("Valid Email id")
# else:
#     print("Invalid Email id")

# import re
# mo = input("Enter number: ")
# obj = re.fullmatch("\d+", mo)   # only digits allowed

# if obj != None:
#     print("Valid number")
# else:
#     print("Invalid number")

# import os,sys
# fname=input("enter file name:")
# if os.path.isfile(fname):
#     print("file exits:",fname)
#     f=open(fname,"r")
# else:
#     print("file does not exits:",fname)
#     sys.exit(0)
# print("the content of file is:")
# data=f.read()
# print(data)