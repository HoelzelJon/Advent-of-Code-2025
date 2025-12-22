def max_value(digits, count):
    if count == 1:
        return max(digits)
    offset = count - 1
    first_digit = max(digits[: -offset])
    first_idx = digits.index(first_digit)
    return (first_digit * (10 ** offset)) + max_value(digits[first_idx+1:], count-1)

with open("input.txt") as f:
    total_1 = 0
    total_2 = 0
    for line in f:
        digits = [int(n) for n in line.strip()]
        total_1 += max_value(digits, 2)
        total_2 += max_value(digits, 12)
    print(f"p1: {total_1}")
    print(f"p2: {total_2}")
