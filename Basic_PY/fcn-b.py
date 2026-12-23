def calculate(a, b):
    return a + b, a - b, a * b, a/b, a//b, a%b, a**b

result = calculate(10, 4)

print(result)

print("===============================")

def square(n):
    return n*n
for i in range(1,11):
    print(square(i))
print("============================")


# function with while loop

def cube(m):
    return m*m*m
i = 1
while i <= 11:
    print(cube(i))
    i +=1
print("=================================================")

def quad(d):
    return d*d*d*d
a = int(input("enter the number :"))
for i in range(1, a+1):
    print(i,"quadatic value",quad(i))
print("=================================================")

def square(n):
    for i in range(1,n+1):
        print(i,"the square value is",i*i)
a = int(input("enter the number:"))
square(a)
