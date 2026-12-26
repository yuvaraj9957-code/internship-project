e="yuvara@j.com"

t=(".com",".in",".org")


if e=="":
    print("not valid")
elif (("." not in e) or ( "@"  not in e)):
    print("not valid")
elif e.count("@")>1:
    print("not valid")
elif  e.endswith(t)  != True:
    print("not valid")
elif len(e)>254:
    print("not valid")
elif (e[0].isalnum() and  e[-1].isalnum())    != True:
    print("not valid")

else:
    print("valid")
