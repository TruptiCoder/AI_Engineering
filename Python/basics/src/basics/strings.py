s = "  Hello, World  "
s.strip(); print(s)
s.lower(); print(s)
s.upper(); print(s)
s.title(); print(s)
s.split(","); "-".join(["a", "b"]); print(s)
s.replace("World", "Python"); print(s)
print(s.find("lo")); # -1 if absent
print(s.count("l")); 
print("lo" in s)
s.strip().startswith("He"); print(s)
s.strip().endswith("ld"); print(s)
print("abc"[::-1])
print("42".isdigit()); 
print("abc".isalpha())

name, pi, n = "Trupti", 3.14159, 1234567
print(f"{name!r}") #'Trupti'
print(f"{pi:.2f}") # 3.14
print(f"{n:,}") # 1,234,567
print(f"{name:>10}|{name:^10}|{name:<10}")
print(f"{7:03d}") # 007
print(f"{0.256:.1%}") # 25.6%
print(f"{n=}") # n=1234567