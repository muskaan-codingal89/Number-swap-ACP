a = 10
b = 20
c = 30

# 1. Save a's value before it gets overwritten
temp = a

# 2. Shift the variables
a = b  # a is now 20
b = c  # b is now 30
c = temp  # c gets the original value of a (10)

print(f"After traditional swap: a = {a}, b = {b}, c = {c}")