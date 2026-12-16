import math

print("Task 1")

def func1(x):
    return x**2/(10 + 1)

a1, b1 = -2, 5
N = [10, 100, 1000]
for i in N:
    h = (b1 - a1)/i
    S = 0
    for j in range(i):
        x_i = a1 + j*h
        S += func1(x_i)*h
    print(f"N={i}: {S:.2f}")

print("Task 2")

def func2(x):
    return x**2/(10 + 1)

a2, b2 = -2, 5
N = [10, 100, 1000]
for i in N:
    h = (b2 - a2)/i
    S1 = (func2(a2) + func2(b2))/2
    for j in range(i):
        x_i = a2 + j*h
        S1 += func2(x_i)
    S1 *= h
    print(f"N={i}: {S1:.2f}")
    
print("Task 3")




print("Task 4")

n4 = int(input())
treasures = []
for i in range(n4):
    x, y = map(int, input().split())
    treasures.append((x, y))
ax, ay = map(int, input().split())
min_dist = float('inf')
closest_treasures = None
for tx, ty in treasures:
    dist = math.hypot(tx - ax, ty - ay)
    if dist < min_dist:
        min_dist = dist
        closest_treasures = (tx, ty)
print(min_dist, closest_treasures)