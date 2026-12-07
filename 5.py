from itertools import product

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
seen, to_try = set(), {0}
while to_try:
    screen = to_try.pop()
    for b in range(len(buttons)):
        if not (screen, b) in seen:
            result = press(screen, buttons[b])
            seen.add((screen, b))
            results.add(result)
            to_try.add(result)
print("Part 2:", sum(results))