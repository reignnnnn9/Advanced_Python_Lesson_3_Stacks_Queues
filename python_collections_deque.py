from collections import deque

# Create an efficient queue
queue = deque()

# Enqueue operations (add to rear)
queue.append("First")
queue.append("Second")
queue.append("Third")

print(f"Queue: {list(queue)}") # ["First", "Second","Third"]
print(f"Front Item: {queue[0]}") # Peek at front: First

# Dequeue operations (remove from front)
front_item = queue.popleft() # Dequeue returns: First
print(f"Dequeued: {front_item}")
print(f"Queue after dequeue: {list(queue)}") # returns: ["Second", "Third"]

# Check if empty
is_empty = len(queue) == 0
print(f"Is empty: {is_empty}")