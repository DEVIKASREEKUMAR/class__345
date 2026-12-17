#cal total and average
eng= 80
maths =90
sci= 95
total = eng+ maths+sci
print(total)
avg=total/3
print(avg)


#are of rec
l=10
b=5 
area=l*b 
print(area)

#last digit find modulus
n=1234678
num=n%10
s=n%1000
print(num)
print(s)


#to get the same num remocing last dig do floor div with 10,100
n=12334567
num=n//10
num=n//100
print(num)


#power

n=2*2*2*2*2
k=3**4
s=5**3
print(n)
print(k)
print(s)


#comparison

a=4
b=24
print(a==b)
print(a!=b)
print(a<=b)
print(a>=b)

#pass mark 

mark=45
pass_mark=40
print(mark>=40)


#logical
a=10
b=20
print(a>15 and b<20)
print(a>10 or b>20)
print(not(a>5))

marks=65
attendance=80
print(marks>=60 and attendance>=75)


#membership

a = "dance"
print("b" in a)
print("e" not in a)

students=["anu","devika","anna"]
print("anu"in students)
print("anu"not in students)


#identity
a=[1,2,3]
b=[1,2,3]
print(id(a))
print(id(b))
print(a is b)   #id refers to the m/y location
c=a
print(c is a)
print(id(c))


k=1
b=1
print(k is b)
print(id(k))
print(id(b))


#precedance
k=1+2*5
print(k)

l=(1+2)*5
print(l)



#check even or odd
n=print(int(input("enter the num")))
if n % 2==0:
    print("even")
else:
    print("odd")    


