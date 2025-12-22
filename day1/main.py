n = 50
landed_on_zero = 0
passed_zero = 0

with open('input.txt') as f:
    for line in f:
        change = int(line[1:])
        new_n, low_range, high_range = (n - change, n - change, n) if line.startswith("L") else (n + change, n, n + change)
        low_pass_check = low_range + 1 if low_range % 100 == 0 else low_range
        high_pass_check = high_range - 1 if high_range % 100 == 0 else high_range
        passed_zero += (high_pass_check // 100) - (low_pass_check // 100)
        n = new_n
        if n % 100 == 0:
            landed_on_zero += 1

print(f"landed on zero {landed_on_zero} times")
print(f"crossed zero {passed_zero + landed_on_zero} times")
