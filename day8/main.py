import math
import itertools

def dist(p1, p2):
    return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2 + (p1[2] - p2[2]) ** 2

def get_product_of_top_circuit_sizes(circs):
    circuit_sizes = [len(c) for c in circs]
    circuit_sizes.sort(key = lambda x : -x)
    return circuit_sizes[0] * circuit_sizes[1] * circuit_sizes[2]

with open("input.txt") as f:
    locs = []
    for line in f:
        locs.append([int(n) for n in line.strip().split(',')])
    
    # list of pairs of indices of locs, sorted by the pairs' distances from each other
    all_pairs = [(x, y) for x in range(len(locs)-1) for y in range(x+1, len(locs))]
    all_pairs.sort(key = lambda x: dist(locs[x[0]], locs[x[1]]))

    circuits = [[x] for x in range(len(locs))]
    for it, to_merge in enumerate(all_pairs):
        circ_idx1 = -1
        circ_idx2 = -1
        for idx, circ in enumerate(circuits):
            if to_merge[0] in circ:
                circ_idx1 = idx
            if to_merge[1] in circ:
                circ_idx2 = idx
        if circ_idx1 != circ_idx2:
            circuits[circ_idx1].extend(circuits[circ_idx2])
            circuits.pop(circ_idx2)
        
        if it == 999:
            print(f"p1: {get_product_of_top_circuit_sizes(circuits)}")
        if len(circuits) == 1:
            print(f"p2: {locs[to_merge[0]][0] * locs[to_merge[1]][0]}")
            break
