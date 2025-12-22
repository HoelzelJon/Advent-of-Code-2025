import math

def digits(n):
    return 1 + math.floor(math.log10(n))

def divisors(n):
    return [k for k in range(2, n+1) if n % k == 0]

with open("input.txt") as f:
    for line in f:
        part1_sum = 0
        part2_sum = 0
        for id_range in line.split(","):
            low, high = [int(s) for s in id_range.split("-")]

            for i in range(low, high + 1):
                d = digits(i)
                for n_splits in divisors(d):
                    split_size = d // n_splits
                    pow10 = 10 ** split_size
                    mismatch = False
                    final = i % pow10
                    for j in range(1, n_splits):
                        if (i // (pow10 ** j)) % pow10 != final:
                            mismatch = True
                            break
                    if not mismatch:
                        part2_sum += i
                        if n_splits == 2:
                            part1_sum += i
                        break


        print(f"total of invalid IDs (part 1): {part1_sum}")
        print(f"total of invalid IDs (part 2): {part2_sum}")
