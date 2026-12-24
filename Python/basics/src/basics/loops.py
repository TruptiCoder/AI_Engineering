for i in range(0, 10, 2):
    print(i, end=" ")
print()
    
names = ["Trupti", "Shweta", "Kadambari", "Priya", "Snehal"]
for i, name in enumerate(names, start=1):
    print(f"i = {i}, item = {name}")

scores = [91, 92, 93, 94, 95]
for name, score in zip(names, scores):
    print(f"name = {name}, score = {score}")
    
n = 5
while n > 0:
    print(n, end=" ")
    n -= 1;
print()

for x in names:
    print(x)
    if x == "Unnati":
        break;
else:
    print("not found")
    
squares = [x*x for x in range(10) if x % 2 == 0]
print(f"squares = {squares}")

labels = ["even" if x % 2 == 0 else "odd" for x in range(10)]
print(f"labels = {labels}")

matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]
flat = [v for row in matrix for v in row]
print(f"flat = {flat}")

lengths = {w: len(w) for w in names}
print(f"lengths = {lengths}")

unique = {w.lower() for w in names}
print(f"unique = {unique}")

total = sum(x*x for x in range(10)) # generator expression
print(f"total = {total}")

status = 200
match status:
    case 200 | 201: print('Ok')
    case 404: print("missing")
    case _: print("other")