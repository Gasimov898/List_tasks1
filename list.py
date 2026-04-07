##auto
##import random
##a=[random.randint(0,100)for i in range(10)]
##print(a)

##nonauto
##ededler = [ int(x) for x in input().split()]
##print(ededler)

##Task 1
##a = (4,6,3,9,12,24,24,76,63)
##for i in range(0, len(a)):
##    if a[i]==24:
##        print(i)

##Task 2
##a = (4,6,3,9,12,24,24,76,63)
##for i in range(0, len(a)):
##    if a[i]%3==0:
##        print(a[i])
##import random
##a=[random.randint(0,100)for i in range(10)]
##a = [ int(x) for x in input().split()]
##b = float("-inf")
##c = float("-inf")
##for i in a:
##    if i > b:
##        if b > c:
##            c = b
##        b = i
##    elif i > c and i!=b:
##        c = i
##print(a)
##print(b,c)

##Task 3
##import random
##a=[random.randint(0,100)for i in range(10)]
##print(a)
##for i in range(len(a)):
##    a[i]= a[i]+5
##print(a)

##Task4
##import random
##a=[random.randint(0,100)for i in range(10)]
##b=[]
##for i in range(len(a)):
##    if a[i]%2!=0:
##        b=b+[a[i]]
##print(a)
##print(b)

##Task 5
##import random
##
##a=[random.randint(0,10)for i in range(7)]
##s=0
##f=1
##b=float("-inf")
##c= float("+inf")
##for i in range(0,len(a)):
##    s= s+a[i]
##    f= f*a[i]
##    t=s/(len(a))
##    if a[i]> b:
##        b=a[i]
##        maxi=i
##    if c > a[i]:
##        c=a[i]
##        mini=i
##print(a)
##print('cem:',s)
##print('hasil:',f)
##print('ededi orta:',t)
##print('en boyuk:', b,'indeks:',maxi)
##print('en kicik:', c,'indeks:',mini)

##Task6
##import random
##a=[random.randint(0,100)for i in range(10)]
##s=0
##t=0
##c=0
##n=0
##for i in a:
##    if i<50:
##        s=s+i
##        t=t+1
##    else:
##        c=c+i
##        n=n+1
##s=s/t
##c=c/n
##print(a)
##print(f" [0,50) araliginda ededi orta = {s}")
##print(f" [50,100] araliginda ededi orta = {c}")

##Task 7
##a=[]
##for i in range(1,16):
##    a=a+[i*i]
##b= a[0:4]
##c= a[10:15]
##print(b)
##print(c)

##Task9
##import random
##a = [ int(x) for x in input().split()]
##b = [ int(x) for x in input().split()]
##t= 0
##for i in a:
##    for x in b:
##        if i==x:
##            t=1
##if t==0:
##    print(f" List1= {a} List2 = {b} Cavab: ortaq yoxdur")
##else:
##    print(f" List1= {a} List2 = {b} Cavab: ortaq var")















