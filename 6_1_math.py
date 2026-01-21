f = open("6_input.txt","r")
r = f.read().splitlines()

l = []
sum = 0

for i in r:
    l.append(i.split())

for j in range(len(l[0])):
    op = ""
    for a in range(len(l)-1):
        op += l[a][j]+l[len(l)-1][j]

    sum+=eval(op[:len(op)-1])
print(sum)