f = open("4_input.txt","r")
r = f.read().splitlines()

row = len(r)
col = len(r[0])
count = 0
prev_count = -1

while(True):
    temp = []
    for a in range(row):
        temp.append(list(r[a]))
        
    for i in range(row):
        for j in range(col):
            
            if temp[i][j] == "@":
                
                if i==0:
                    dwn = temp[i+1][j]

                    if j==0:
                        rgt = temp[i][j+1]
                        dwnrgt = temp[i+1][j+1]
                        sub = rgt+dwn+dwnrgt
                    elif j==col-1:  
                        lft = temp[i][j-1]
                        dwnlft = temp[i+1][j-1]
                        sub = dwn+lft+dwnlft
                    else:
                        rgt = temp[i][j+1]
                        lft = temp[i][j-1]
                        dwnrgt = temp[i+1][j+1]
                        dwnlft = temp[i+1][j-1]
                        sub = rgt+dwn+dwnrgt+lft+dwnlft

                    if sub.count("@") < 4:
                        temp[i][j] = 'X' 
                        count+=1

                elif j==0:
                    rgt = temp[i][j+1]
                    up = temp[i-1][j]
                    uprgt = temp[i-1][j+1]

                    if i == row-1:
                        sub = rgt+up+uprgt
                    else:
                        dwn = temp[i+1][j]
                        dwnrgt = temp[i+1][j+1]
                        sub = rgt+up+uprgt+dwn+dwnrgt
                    
                    if sub.count("@") < 4:
                        temp[i][j] = 'X' 
                        count+=1

                elif i==row-1:
                    lft = temp[i][j-1]
                    up = temp[i-1][j]
                    uplft = temp[i-1][j-1]

                    if j==col-1:
                        sub = lft+up+uplft
                    else:
                        rgt = temp[i][j+1]
                        uprgt = temp[i-1][j+1]
                        sub = lft+up+uplft+rgt+uprgt
                    
                    if sub.count("@") < 4:
                        temp[i][j] = 'X'
                        count+=1

                elif j==col-1:
                    lft = temp[i][j-1]
                    up = temp[i-1][j]
                    uplft = temp[i-1][j-1]
                    dwn = temp[i+1][j]
                    dwnlft = temp[i+1][j-1]
                    sub = lft+up+uplft+dwn+dwnlft
                    
                    if sub.count("@") < 4:
                        temp[i][j] = 'X'
                        count+=1

                else:
                    rgt = temp[i][j+1]
                    lft = temp[i][j-1]
                    up = temp[i-1][j]
                    dwn = temp[i+1][j]
                    uprgt = temp[i-1][j+1]
                    uplft = temp[i-1][j-1]
                    dwnrgt = temp[i+1][j+1]
                    dwnlft = temp[i+1][j-1]
                    sub = rgt+lft+up+dwn+uprgt+uplft+dwnrgt+dwnlft

                    if sub.count("@") < 4:
                        temp[i][j] = 'X'
                        count+=1
    
    if count == prev_count:
        break
    
    prev_count = count
    
    r = [''.join(row) for row in temp]
            
print(count)


