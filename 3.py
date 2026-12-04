part1, part2, trees = 0, 0, set()
for row, line in enumerate(open("./input/3").read().splitlines()):
    for col, char in enumerate(line):
        if char == '#':
            trees.add((row, col))
for t1 in trees:
    for t2 in trees:
        if t1[0] <= t2[0] and t1[1] < t2[1]:
            xc, yc = (t1[0] + t2[0]) / 2, (t1[1] + t2[1]) / 2
            xd, yd = (t1[0] - t2[0]) / 2, (t1[1] - t2[1]) / 2
            t3, t4 = (xc - yd, yc + xd), (xc + yd, yc - xd)
            if {t3, t4}.issubset(trees):
                part2 += 1
                if t1[0] == t4[0]:
                    part1 += 1
print("Part 1:", part1, "\nPart 2:", part2)