from palette import colors, show
from plots import plot_colors

def high_red(color_dict):
    """Return the names of colors whose red channel is above 200.""" 
    names = []
    for name, color in color_dict.items():
        if color[0] > 200:
            names.append(name)
    return names

print(high_red(colors))

def high_green(color_dict):
    """Return the names of colors whose green channel is at least 128.""" 
    names = []
    for name, color in color_dict.items():
        if color[1] >= 128:
            names.append(name)
    return names

print(high_green(colors))

def dark_colors(color_dict):
    """Return the names of colors whose colors add up to less than 300.""" 
    names = []
    for name, color in color_dict.items():
        if sum(color) < 300:
            names.append(name)
    return names

print(dark_colors(colors))

def high_red_short(color_dict):
    """Return the names of colors whose red channel is above 200"""
    return [name for name, color in color_dict.items() if color[0] > 200]

print(high_red_short(colors) == high_red(colors))

def high_green_short(color_dict):
    """Return the names of colors whose green channel is at least 128"""
    return [name for name, color in color_dict.items() if color[1] >= 128]

print(high_green_short(colors) == high_green(colors))

print(colors["orange"])
print(colors["teal"])
print(len(colors))

plot_colors(colors, "colors3d.png")

def first_high_red(color_dict):
    """Return the name of the first color whose red channel is above 100, or None."""
    for name, color in color_dict.items():
        if color[0] > 200:
            return name
    return None
print(first_high_red(colors)) 

def first_within(target, color_dict, limit):
    """Return the name of the first color within limit of target, or None."""
    for name, color in color_dict.items():
    # Use the exact same distance formula from your other file here:
        distance = (
        (target[0] - color[0]) ** 2
        + (target[1] - color[1]) ** 2
        + (target[2] - color[2]) ** 2
    ) ** 0.5
    if distance <= limit:
        return name
    return None


# Use colors["teal"] instead of teal
print(first_within(colors["teal"], colors, 200))
