from collections import deque

arr = deque([10, 20, 30])
print(arr)
print(len(arr))
for i in range(len(arr)):
    print("Remove:", arr.popleft())

if not arr:
    print("Queue is empty")