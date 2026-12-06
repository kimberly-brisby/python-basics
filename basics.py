def brightness(r,g,b):
    """Return the three channels added together."""
    return r + g + b

r = 255
g = 0
b = 375


color = (f"rgb({r}, {g}, {b})")
print(color)

total = brightness(r,g,b)
print(total)

if total > 600:
    print("light")
    print("Use dark text on this color.")
elif total > 300:
    print("medium")
else:
    print("dark")

    print(brightness(255,0,375))
    
def describe(r, g, b):
    """Return light, medium, or dark for a color."""
    total = brightness(r, g, b)
    if total > 600:
        return "light"
    elif total > 300:
        return "medium"
    else:
        return "dark"


print(describe(255, 255, 255))
print(describe(255, 165, 0))
print(describe(0, 0, 128))


def describe_point(x, y):
    """Describe where a point sits: the origin, on an axis, or , "Q1", "Q2", "Q3", or "Q4", decided by whether x and y are positive or negative."""
    if x == 0 and y == 0:
        return "origin"
    if x == 0 or y == 0:
        return "on an axis"
    return "Q1", "Q2", "Q3", "Q4"


print(describe_point(0, 0))
print(describe_point(0, -5))
print(describe_point(3, 0))
print(describe_point(-3, 4))

 

