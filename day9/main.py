with open("input.txt") as f:
    points = []
    for line in f:
        points.append([int(n) for n in line.strip().split(",")])

    max_size = 0
    for i, first in enumerate(points):
        for second in points[i+1:]:
            size = (max(first[0], second[0]) - min(first[0], second[0]) + 1) * (max(first[1], second[1]) - min(first[1], second[1]) + 1)
            max_size = max(max_size, size)
    print(f"p1: {max_size}")
