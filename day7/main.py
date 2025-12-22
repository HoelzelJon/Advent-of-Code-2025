with open("input.txt") as f:
    lines = []
    for line in f:
        lines.append(line)

    split_count = 0
    lasers = [[True if c == 'S' else False for c in lines[0]]]
    for line in lines[1:]:
        new_lasers = [False for c in line]
        for idx, c in enumerate(line):
            if c == '.':
                if lasers[-1][idx]:
                    new_lasers[idx] = True
            elif c == '^':
                if lasers[-1][idx]:
                    new_lasers[idx - 1] = True
                    new_lasers[idx + 1] = True
                    split_count += 1
        lasers.append(new_lasers)

    print(f"p1: {split_count}")
    
    path_counts = [1 if lase else 0 for lase in lasers[-1]]
    for row in range(len(lasers) - 2, 0, -1):
        new_path_counts = [0 for l in lasers[row]]
        for i in range(len(path_counts)):
            if lasers[row][i]:
                if lines[row+1][i] == '^':
                    new_path_counts[i] = path_counts[i-1] + path_counts[i+1]
                else:
                    new_path_counts[i] = path_counts[i]
        path_counts = new_path_counts
    result = [c for c in path_counts if c != 0][0]
    print(f"p2: {result}")
