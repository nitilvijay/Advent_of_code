f = open("5_input2.txt", "r")
f1 = open("5_input1.txt", "r")

l = f.read().splitlines()
l1 = []

r = f1.read().splitlines()
count = 0

for i in l:
    rng = i.split("-")
    start = int(rng[0])
    end = int(rng[1])

    l1.append([start, end])

for j in r:
    for a in l1:
        if int(j) >= a[0] and int(j)<=a[1]:
            count+=1
            flag = True
            break

print(count)