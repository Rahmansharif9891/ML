# Create an empty queue using a Python list
arr = []

# Display the empty queue
print(arr)

# Enqueue: Insert elements at the rear
arr.append(10)
arr.append(20)
arr.append(30)
arr.append(40)
arr.append(50)

# Display the queue after insertion
print(arr)

# Dequeue: Remove the front element (10) & (20)
arr.pop(0)
print(arr)
arr.pop(0)
print(arr)

# Display the total number of elements
print(len(arr))

# Positive slicing: Display elements from index 0 to 1
print(arr[0:2])

# -ve slicing
print(arr[-3:-2])

print("Front:",arr[:3])
print("Size",len(arr))
print("Rear",arr[-3:])

# Print a separator
print("==========================")

# Peek: Display the front element 
print("Front:",arr[0])

# Display the queue size
print("Size",len(arr))

# Display the rear element
print("Rear",arr[-1])

#arr.append(60)  # Push
arr.pop()       # Pop 60

print("Size",len(arr))
print(arr)
