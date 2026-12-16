import random

print("Задание A")
ticket = []
while len(ticket) < 6:
    num = random.randint(1, 49)
    if num not in ticket:
        ticket.append(num)
print(*ticket)


print("\nЗадание B")
sales = list(map(int, input().split()))
growth = []
for i in range(1, len(sales)):
    if sales[i] > sales[i-1]:
        growth.append(sales[i])
print(*growth)


print("\nЗадание C")
X = int(input())
heights = list(map(int, input().split()))
position = 1
for h in heights:
    if h >= X:
        position += 1
    else:
        break
print(position)


print("\nЗадание D")
tosses = []
while True:
    result = random.choice(['О', 'Р'])
    tosses.append(result)
    if len(tosses) >= 3 and tosses[-1] == tosses[-2] == tosses[-3]:
        break
print(" ".join(tosses), f"(попыток: {len(tosses)})")


print("\nЗадание E")
depths = list(map(int, input().split()))
treasures = []
for i in range(1, len(depths) - 1):
    if depths[i] > depths[i-1] and depths[i] > depths[i+1]:
        treasures.append(depths[i])
if treasures:
    max_depth = max(treasures)
    depths.remove(max_depth)
print(*depths)


print("\nЗадание F")
card = input().strip()
digits = [int(d) for d in card]
total_sum = 0
for i in range(len(digits)):
    if i % 2 == 0:
        val = digits[i] * 2
        if val > 9:
            val -= 9
        total_sum += val
    else:
        total_sum += digits[i]
if total_sum % 10 == 0:
    print("Корректный номер")
else:
    print("Некорректный номер")


print("\nЗадание G")
n = int(input())
for _ in range(n):
    word = input().strip()
    if len(word) > 10:
        abbr = f"{word[0]}{len(word) - 2}{word[-1]}"
        print(abbr)
    else:
        print(word)


print("\nЗадание H")
n = int(input())
count = 0
for _ in range(n):
    p, q = map(int, input().split())
    if q - p >= 2:
        count += 1
print(count)


print("\nЗадание I")
n, k = map(int, input().split())
a = list(map(int, input().split()))
k = k % n
if k > 0:
    shifted = a[-k:] + a[:-k]
else:
    shifted = a
print(*shifted)


print("\nЗадание L")
N, K = map(int, input().split())
people = list(range(1, N + 1))
eliminated = []
idx = 0
while len(people) > 1:
    idx = (idx + K - 1) % len(people)
    eliminated.append(people.pop(idx))
print(*eliminated, "/", people[0])


print("\nЗадание M")
raw_input = input()

clean_string = raw_input.replace('[', '').replace(']', '').replace('"', '').replace("'", "")

dirty_data = clean_string.split(',')

clean_data = []
grades_map = {
    "5": 5, "отл": 5,
    "4": 4, "хор": 4,
    "3": 3, "уд": 3,
    "2": 2, "неуд": 2
}

for item in dirty_data:
    item = item.strip()
    if item in grades_map:
        clean_data.append(grades_map[item])

clean_data.sort(reverse=True)
print(clean_data)

print("\nЗадание Q")
n = int(input())
commands = input().split()
x = 0
y = 0
for cmd in commands:
    if cmd == 'U':
        y += 1
    elif cmd == 'D':
        y -= 1
    elif cmd == 'L':
        x -= 1
    elif cmd == 'R':
        x += 1
distance = abs(x) + abs(y)
print(f"{x} {y} / {distance}")