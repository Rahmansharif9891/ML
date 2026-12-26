
def greet():
    print("Salam")

greet()

print("=========================")
def add(a,b):
    return a+b
result = add(10,20)
print(result)

print("=======================")
def multiply(q, w):
    return q * w

print(multiply(30, 20))

print("==============================")
def subtract(e , y):
    return e - y
print(subtract(50,25))


print("=========================")
def add(a, b):
    return a + b
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("Sum:", add(x, y))



print("=============")
def square(num):
    return(num*num)
a = int(input("enter the number: "))
print(square(a))

print("=====================================")
# fuction with a loop
def even_numbers(n):
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i)

even_numbers(100)