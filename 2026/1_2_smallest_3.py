import heapq

f = open("1_input.txt", "r")
d = {}
top = []

for num in f:
    num = int(num)
    d[num] = d.get(num, 0) + 1
l = d.items()



print(top)
mul = top[0][0] * top[1][0] * top[2][0]
print(mul)