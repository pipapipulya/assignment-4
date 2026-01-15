import tracemalloc
import time
from collections import deque

tracemalloc.start()
start_time = time.time()

with open('input.txt', 'r') as f:
    lines = f.readlines()

M = int(lines[0])
queue = deque()
min_queue = deque()
results = []

for line in lines[1:]:
    cmd = line.strip().split()
    if cmd[0] == '+':
        num = int(cmd[1])
        queue.append(num)
        while min_queue and min_queue[-1] > num:
            min_queue.pop()
        min_queue.append(num)
    elif cmd[0] == '-':
        if queue:
            removed = queue.popleft()
            if min_queue and removed == min_queue[0]:
                min_queue.popleft()
    elif cmd[0] == '?':
        if min_queue:
            results.append(str(min_queue[0]))

with open('output.txt', 'w') as f:
    f.write('\n'.join(results))

_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
end_time = time.time()

print(f"Пиковая память: {peak / 1024} КБ")
print(f"Время выполнения: {end_time - start_time} секунд")