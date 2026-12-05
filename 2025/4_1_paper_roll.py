f = open("4_input.txt","r")
r = f.read().splitlines()

row = len(r)
col = len(r[0])
count = 0

temp = []

for a in range(row):
    temp.append(list(r[a]))

for i in range(row):
    for j in range(col):
        
        if r[i][j] == "@":
            
            if i==0:
                dwn = r[i+1][j]

                if j==0:
                    rgt = r[i][j+1]
                    dwnrgt = r[i+1][j+1]
                    sub = rgt+dwn+dwnrgt
                elif j==row-1:
                    lft = r[i][j-1]
                    sub = dwn+lft
                else:
                    rgt = r[i][j+1]
                    lft = r[i][j-1]
                    dwnrgt = r[i+1][j+1]
                    dwnlft = r[i+1][j-1]  # fix: was j+1
                    sub = rgt+dwn+dwnrgt+lft+dwnlft


                if sub.count("@") < 4:
                    count+=1
                    temp[i][j] = "X"
            elif j==0:

                rgt = r[i][j+1]
                up = r[i-1][j]
                uprgt = r[i-1][j+1]     # fix: was j+i

                if i == row-1:
                    sub = rgt+up+uprgt
                else:
                    dwn = r[i+1][j]
                    dwnrgt = r[i+1][j+1]

                    sub = rgt+up+uprgt+dwn+dwnrgt
                if sub.count("@") < 4:
                    count+=1
                    temp[i][j] = "X"

            elif i==row-1:
                lft = r[i][j-1]
                up = r[i-1][j]
                uplft = r[i-1][j-1]

                if j==col-1:
                    sub = lft+up+uplft
                else:
                    rgt = r[i][j+1]
                    uprgt = r[i-1][j+1]

                    sub = lft+up+uplft+rgt+uprgt
                if sub.count("@") < 4:
                    count+=1
                    temp[i][j] = "X"

            elif j==col-1:
                lft = r[i][j-1]
                up = r[i-1][j]
                uplft = r[i-1][j-1]

                if i==0:
                    sub = lft+up+uplft
                else:
                    dwn = r[i+1][j]
                    dwnlft = r[i+1][j-1]

                    sub = lft+up+uplft+dwn+dwnlft
                if sub.count("@") < 4:
                    count+=1
                    temp[i][j] = "X"

            else:
                rgt = r[i][j+1]
                lft = r[i][j-1]
                up = r[i-1][j]
                dwn = r[i+1][j]
                uprgt = r[i-1][j+1]
                uplft = r[i-1][j-1]
                dwnrgt = r[i+1][j+1]
                dwnlft = r[i+1][j-1]

                sub = rgt+lft+up+dwn+uprgt+uplft+dwnrgt+dwnlft

                if sub.count("@") < 4:
                    count+=1
                    temp[i][j] = "X"
            
print(count)


