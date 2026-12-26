a = ()                  # Empty tuple
b = (10, 20, 30)         # Integer tuple
c = (10, "Python", 3.5)  # Heterogeneous tuple
d = (10,)               # Single-element tuple
print(a)
print(b)
print(c)
print(d)


t = (10, 20, 30, 40, 50)
print(t[0])   # 10
print(t[-1])  # 50

print(len(t))  # 5
print(max(t))  # 50
print(min(t))  # 10
print(sum(t))  # 150


t = (10, 20, 30)
a, b, c = t
print(a)  # 10
print(b)  # 20
print(c)  # 30


t = ((10, 20), (30, 40))
print(t[0][1])  # 20


t = (10, 20, 30)
for x in t:
    print(x)


t = (10, 20, 30)
i = 0
while i < len(t):
    print(t[i])
    i += 1


squares = tuple(x**2 for x in range(1, 6))
print(squares)    


t = (10, 20, 30)
t[0] = 100     # show error bcz tup is immutable