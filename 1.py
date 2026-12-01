idcount = {}
for idnum in [int(i) for i in open("./input/1").read().splitlines()]:
    idcount[idnum] = idcount.get(idnum, 0) + 1
sort = sorted(idcount.items(), key=lambda i: i[1])
print("Part 1:", sort[-1][0] * sort[-2][0] * sort[-3][0])
print("Part 2:", sort[0][0] * sort[1][0] * sort[2][0])