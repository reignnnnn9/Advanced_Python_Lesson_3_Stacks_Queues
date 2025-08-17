# Using Python list as a stack

stack = []

# Push operations (add to top)
stack.append("First")  # Push
stack.append("Second") # Push
stack.append("Third")  # Push

print(f"Stack: {stack}") 
print(f"Top item: {stack[-1]}") # gives Third - Peek at top of list(stack)

# Pop operations (remove from top)
top_item = stack.pop() # Pop returns Third
print(f"Popped: {top_item}")
print(f"Stack after pop: {stack}") # returns ["First", "Second"]

# Check if empty 
is_empty = len(stack) == 0
print(f"Is empty: {is_empty}")

# Key Stack operations with Python lists:

# Push: list.append(item)
# Pop: list.pop()
# Peek: list[-1]