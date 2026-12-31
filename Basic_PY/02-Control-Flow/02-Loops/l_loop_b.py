a = []                  # Empty list
b = [10, 20, 30]         # Integer list
c = list((10, 20, 30))   # Using constructor
print(a)
print(b)
print(c)
print(b[0])   # 10
print(b[-1])  # 50

squares = [x**2 for x in range(1, 6)]
print(squares)

squares = []
for x in range(1, 6):
    squares.append(x**2)

print(squares)

even = [x for x in range(1, 11) if x % 2 == 0]
print(even)


# Tuple packing
t = (10, 20, 30,40,50)
# Tuple unpacking
a, *b, c = t
print(a)
print(b)
print(c)
print(b)

l = [[0 for i in range(3)] for j in range(4)]
# [0,0,0] for j in range(4) = [[0,0,0]*4(0,1,2,3)]
print(l)

q = [[i for i in range(4)] for j in range(3)]
print(q)