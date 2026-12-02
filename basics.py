r = 255
g = 165
b = 0
name = "orange"

print(f"rgb({r}, {g}, {b})")
print(f"{name} is rgb({r}, {g}, {b})")

total = r+g+b
print(total)

if total > 600:
    print("light")
    print("Use dark text on this color.")
elif total > 300:
    print("medium")
else:
    print("dark")

