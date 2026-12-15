import math

from palette import colors


def distance_2d(p, q):
    """Return the straight-line distance between two 2D points."""
    dx = q[0] - p[0]
    dy = q[1] - p[1]
    return math.sqrt(dx**2 + dy**2)


print(distance_2d((0, 0), (3, 4)))


def distance_3d(p, q):
    """Return the straight-line distance between two 3D points."""
    dx = q[0] - p[0]
    dy = q[1] - p[1]
    dz = q[2] - p[2]
    return math.sqrt(dx**2 + dy**2 + dz**2)


print(distance_3d(colors["red"], colors["orange"]))

red = colors["red"]
for name, color in colors.items():
    d = distance_3d(red, color)
    print(f"{name}: {d:.1f}")


def distances_from(target, color_dict):
    """Return the distance from target to every color, rounded to one decimal."""
    distances = []
    for name, color in color_dict.items():
        d = distance_3d(target, color)
        distances.append(round(d, 1))

    return distances


print(distances_from(red, colors))

def within(target, color_dict, limit):
    """Return the names of color with no limit from target."""
    names = []
    for name, color in color_dict.items():
        if distance <= limit:
            print(name) 
        pass

    return names