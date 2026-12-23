x = [1,2,3,4]
y = x
x[0]=999
print(x)
print(y)

a = [10, 20, 30]
b = a

print(id(a))
print(id(b))
print(a is b)


a = [10, 20, 30]
b = a.copy()
b.append(40)
print(a)  # [10, 20, 30]
print(b)  # [10, 20, 30, 40]