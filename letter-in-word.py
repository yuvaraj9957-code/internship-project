a=input("enter the name:")
b=input("letter:")
one=0
 
for i in a:
    if i==b:
        one+=1

if one==0:
    print("not present")
else:
    print(f"{one} times {b}")