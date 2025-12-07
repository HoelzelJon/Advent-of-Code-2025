with open("input.txt") as f:
    ranges = []
    fresh_count = 0
    for line in f:
        if "-" in line:
            dash_idx = line.index("-")
            range_low = int(line[:dash_idx])
            range_high = int(line[dash_idx+1:])

            ranges.append([range_low, range_high])
        elif len(line.strip()) > 0:
            val = int(line)
            fresh = False
            for r in ranges:
                if r[0] <= val <= r[1]:
                    fresh_count += 1
                    break
    print(f"p1: {fresh_count}") 

ranges.sort(key= lambda r: r[0] - r[1])

def simplify(ranges):
    new_ranges = []
    for r in ranges:
        skip = False
        for existing in new_ranges:
            # because we sorted earlier, r must be smaller than the existing range
            if r[1] < existing[0] or r[0] > existing[1]:
                # r does not overlap with existing range; continue checking against ranges
                continue
            if r[0] > existing[0] and r[1] < existing[1]:
                # r falls entirely within existing range; skip
                skip = True
                break
            if r[0] <= existing[0]:
                skip = True
                existing[0] = r[0]
                break
            if r[1] >= existing[1]:
                skip = True
                existing[1] = r[1]
                break
        if not skip:
            new_ranges.append(r)
    return new_ranges


while True:
    new_ranges = simplify(ranges)
    if ranges == new_ranges:
        break
    ranges = new_ranges

total_fresh = 0
for r in new_ranges:
    total_fresh += r[1] - r[0] + 1

print(f"p2: {total_fresh}")
