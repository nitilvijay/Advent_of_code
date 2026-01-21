with open("input.txt") as f:
    lines = f.read().splitlines()

dial = 50
count = 0

for i in lines:
    val = int(i[1:])
    
    for j in range(1,val+1):
        
        if i[0] == "L":
            dial = (dial-1)%100

        else:
            dial = (dial+1)%100
        
        if dial == 0:
            count+=1

print(count)
    
