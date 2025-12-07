with open("other_input.txt") as f:
    problems = []
    for line in f:
        problems.append([s.strip() for s in line.split(' ') if len(s.strip()) > 0])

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
