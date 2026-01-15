import tracemalloc
import time

tracemalloc.start()
start_time = time.time()

with open('input.txt', 'r') as f:
    lines = f.readlines()

N = int(lines[0])
brackets = [line.strip() for line in lines[1:]]

def is_valid(s):
    stack = []
    pairs = {'(': ')', '[': ']', '{': '}', '<': '>'}
    for char in s:
        if char in pairs:
            stack.append(char)
        else:
            if not stack or pairs[stack.pop()] != char:
                return False
    return not stack

results = []
for seq in brackets:
    if is_valid(seq):
        results.append('YES')
    else:
        results.append('NO')

with open('output.txt', 'w') as f:
    f.write('\n'.join(results))

_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
end_time = time.time()
print(f"Пиковая память: {peak / 1024} КБ")
print(f"Время выполнения: {end_time - start_time} секунд")