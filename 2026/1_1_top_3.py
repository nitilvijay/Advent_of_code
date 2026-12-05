import heapq

f = open("1_input.txt", "r")
d = {}

for num in f:
    num = int(num)
    d[num] = d.get(num, 0) + 1
l = d.items()

top = heapq.nlargest(3, l, key=lambda x: x[1])
print(top)
mul = top[0][0] * top[1][0] * top[2][0]
print(mul)