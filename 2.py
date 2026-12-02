def dist(string):
    result = 0
    for char in string:
        result += 1
        while result % 6 != mods[char]:
            result += 1
    return result

mods = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
sort = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}
path = open("./input/2").read().strip()
print("Part 1:", dist(path))
print("Part 2:", dist(sorted(path, key=lambda char: sort[char])))