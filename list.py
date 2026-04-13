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

##Task10
##import random
##c=0
##d=[]
##a= [int(x) for x in input().split()]
##b= [int(x) for x in input().split()]
##for i in range(0,len(a)):
##    if a[i]==b[i]:
##        c=c+1
##        d=d+[a[i]]
##print(f" Tekrarlanan elementlər: {d}")
##print(f" Eyni indeksde yerleshen eyni elementlerin sayi = {c}")
        
##Task11
##a= [int(x) for x in input().split()]
##b= []
##for i in range(1,len(a)):
##    b= b+[a[i]]
##b=b+[a[0]]
##print(a)
##print(b)

##Task 12
##a = [ (x) for x in input().split() ]
##b = [ int(x) for x in input().split() ]
##c = []
##d = []
##for i in range(0,len(a)):
##    d = d + [a[i]] + [b[i]]
##    c = c + [d]
##    d = []
##print(c)

##Task 13
##a = [int(x) for x in input().split()]
##print("List:",a)
##s = 0
##for i in a:
##    if i%2==1:
##        s = s + i
##    else:
##        print(f" ilk cüt ədədinə qədər olan cəm: {s}")
##        break

##Task 14
##import random
##n= int(input())
##a= [random.randint(10,50)for i in range(n)]
##print(f"Listin ölçüsü n: {n}")
##print(f"List1 = {a}")
##b= []
##for i in a:
##    if int(i**(0.5))==i**(0.5):
##        b = b + [i]
##print(f"List2 = {b}")

##Task 15
##import random
##n= int(input())
##a = [random.randint(100,999) for i in range (n)]
##b=[]
##print("List1:",a)
##for i in a:
##    c = i%10
##    d = (i//10)%10
##    if abs(c-d)%2==1 and (c+d)%2==1:
##        b = b + [i]
##print("List2:",b)

##Task 16
##def f(a):
##    t=0
##    for i in range(1,(a//2)):
##        if a%i==0:
##            t=t+1
##    return t
##import random
##n = int(input())
##a = [ random.randint(0,100) for i in range(n) ]
##b=[]
##print(a)
##for i in a:
##    if f(i)==1:
##        b= b + [i]
##print(b)

##Task17
##import random
##a = [ random.randint(-10,10) for i in range(10)]
##b = []
##print(a)
##for i in a:
##    if i<0 and abs(i)%2==0:
##        b= b+ [i]
##print(b)

##Task 18

##Task 19
##a = int(input())
##b = []
##print(a)
##for i in range(1,a+1):
##    if a%i==0:
##        b = b + [i]
##print(b)











   
    










