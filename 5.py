from itertools import combinations, product

def press(screen, button):
    prev = screen
    if '*' in button:
        screen = screen * int(button[1])
    elif '/' in button:
        screen = screen // int(button[1])
    elif 'b' in button:
        screen = screen // 10 if screen >= 10 else 0
    elif 'o' in button:
        screen = int(oct(screen)[2:])
    elif '>' in button:
        screen = int(str(screen).replace(button[0], button[-1]))
    else:
        screen = screen * 10 + int(button)
    return screen if screen <= 9999 else prev

results = set()
buttons = open("./input/5").read()[1:-2].split("] [")
for seq in product(range(len(buttons)), repeat=3):
    screen = 0
    for b in seq:
        screen = press(screen, buttons[b])
    results.add(screen)
print("Part 1:", sum(results))
cache, stack = {}, [0]
while stack:
    screen = stack.pop()
    for b in range(len(buttons)):
        if not (screen, b) in cache.keys():
            result = press(screen, buttons[b])
            cache[(screen, b)] = result
            results.add(result)
            stack.append(result)
print("Part 2:", sum(results))