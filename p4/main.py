with open("input.txt") as f:
    initial_grid = [[c for c in line.strip()] for line in f]

def accessible_indices(grid): 
    width = len(grid)
    height = len(grid[0])
    ret = []
    for x in range(width):
        for y in range(height):
            if grid[x][y] == "@":
                count = 0

                if x == 0 or grid[x-1][y] == ".":
                    count += 1
                if x == 0 or y == 0 or grid[x-1][y-1] == ".":
                    count += 1
                if x == 0 or y == height-1 or grid[x-1][y+1] == ".":
                    count += 1
                if x == width-1 or grid[x+1][y] == ".":
                    count += 1
                if x == width-1 or y == 0 or grid[x+1][y-1] == ".":
                    count += 1
                if x == width-1 or y == height-1 or grid[x+1][y+1] == ".":
                    count += 1
                if y == 0 or grid[x][y-1] == ".":
                    count += 1
                if y == height-1 or grid[x][y+1] == ".":
                    count += 1

                if count > 4:
                    ret.append((x, y))
    return ret

print(f"p1: {len(accessible_indices(initial_grid))}")

total_removed = 0
while True:
    to_remove = accessible_indices(initial_grid)
    if len(to_remove) == 0:
        break
    total_removed += len(to_remove)

    for x, y in to_remove:
        initial_grid[x][y] = "."

print(f"p2: {total_removed}")
