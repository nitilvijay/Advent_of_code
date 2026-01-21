f = open("7_input.txt", "r")
r = f.read().splitlines()

l = []
count = 0
for i in range(len(r[0])):
    l.append(0)

l[int(len(r[0])/2)] = 1

for j in r:
    l1 = list(l)
    for a in range(len(r[0])):
        if j[a] == "^" and l[a] == 1:

            l1[a-1] = 1
            l1[a+1] = 1
            l1[a] = 0

            count += 1

    l = list(l1)
print(count)