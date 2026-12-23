a = set()                 # Empty set
b = {10, 20, 30}          # Integer set
c = {10, "Python", 3.14}  # Heterogeneous set
d = set([10, 20, 30])     # Using constructor
print(a)
print(b)
print(c)
print(d)

# Duplicate element
s = {10, 20, 10, 30, 20}
print(s)


# set insertion & deletion
s = {10, 20, 30}
print("\n",s)
s.add(40)
print("\n",s)
s.update([50, 60])
print("\n",s)
s.remove(20)
print("\n",s)
s.discard(100)
print(s)


# set with loops
s = {10, 20, 30}
for x in s:
    print("\n",x)

# set comprehension
squares = {x**2 for x in range(1, 6)}
print(squares)


#Subset, superset and disjoint sets
print("=============================")
A = {1, 2}
B = {1, 2, 3, 4}
C = {5, 6}
print(A.issubset(B))    # True
print(B.issuperset(A))  # True
print(A.isdisjoint(C))  # True


# frozenset is an immutable version of a set.
print("=============================")
s = frozenset([10, 20, 30])
print(s)