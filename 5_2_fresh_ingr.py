f = open("5_input2.txt", "r")

l = f.read().splitlines()
l1 = []

count = 0

for i in l:
    rng = i.split("-")
    start = int(rng[0])
    end = int(rng[1])

    l1.append([start, end])
    
l1.sort() 

i = 1
while i < len(l1):
    if l1[i][0] <= l1[i-1][1]:
        l1[i-1][1] = max(l1[i-1][1], l1[i][1])
        l1.pop(i)
    else:
        i += 1

for a in l1:
    print(a[1], "-", a[0], "+ 1 = ", a[1] - a[0] + 1)
    count += (a[1] - a[0]) + 1

print(count)
