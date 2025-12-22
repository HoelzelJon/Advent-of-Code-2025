with open("input.txt") as f:
    # problems[x][y] is the xth entry in the yth problem
    problems = []
    lines = []
    for line in f:
        problems.append([s.strip() for s in line.split(' ') if len(s.strip()) > 0])
        lines.append(line)

    total = 0
    for i in range(len(problems[0])):
        value = int(problems[0][i])
        op = problems[-1][i]
        for j in range(1, len(problems) - 1):
            n = int(problems[j][i])
            if op == '*':
                value *= n
            elif op == "+":
                value += n
            else:
                print(f"Unknown operation {op}!")
        total += value
    print(f"p1: {total}")

    start_indices = []
    for idx, c in enumerate(lines[-1]):
        if c in {'+', '*'}:
            start_indices.append(idx)

    total = 0
    for p in range(len(start_indices)):
        low_idx = start_indices[p]
        high_idx = start_indices[p+1] if p < len(start_indices)-1 else len(lines[0])
        result = 0 if lines[-1][low_idx] == "+" else 1
        for i in range(low_idx, high_idx - 1):
            n = 0
            for line in lines[:-1]:
                c = line[i]
                if line[i] != " ":
                    n *= 10
                    n += int(line[i])
            if lines[-1][low_idx] == "+":
                result += n
            else:
                result *= n
        total += result
    print(f"p2: {total}")
