import tracemalloc
import time

tracemalloc.start()
start_time = time.time()

with open('input.txt', 'r') as f:
    lines = f.readlines()

N = int(lines[0])
tokens = lines[1].strip().split()

stack = []

for token in tokens:
    if token.isdigit() or (token[0] == '-' and token[1:].isdigit()):
        # Если это число (или отрицательное)
        stack.append(int(token))
    else:
        b = stack.pop()
        a = stack.pop()
        if token == '+':
            stack.append(a + b)
        elif token == '-':
            stack.append(a - b)
        elif token == '*':
            stack.append(a * b)

with open('output.txt', 'w') as f:
    f.write(str(stack[0]))

_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
end_time = time.time()

print(f"Пиковая память: {peak / 1024} КБ")
print(f"Время выполнения: {end_time - start_time} секунд")