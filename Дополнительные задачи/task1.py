import tracemalloc
import time

tracemalloc.start()
start_time = time.time()

with open('input.txt', 'r') as f:
    lines = f.readlines()

M = int(lines[0])
stack = []
results = []

for line in lines[1:]:
    cmd = line.strip().split()
    if cmd[0] == '+':
        stack.append(int(cmd[1]))
    elif cmd[0] == '-':
        results.append(str(stack.pop()))

with open('output.txt', 'w') as f:
    f.write('\n'.join(results))

_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
end_time = time.time()

print(f"Пиковая память: {peak / 1024} КБ")
print(f"Время выполнения: {end_time - start_time} секунд")