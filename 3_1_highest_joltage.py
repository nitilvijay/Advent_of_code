f = open("3_input.txt", "r")
input = f.read().split('\n')

count = 0

for i in range(len(input)):
    
    max_index = input[i].index(max(input[i]))

    if max_index == len(input[i])-1 :
        alt_max = max(input[i][:len(input[i])-1])
        max_num = int(alt_max+input[i][max_index])

        count+=max_num
    
    else:

        sub = input[i][max_index+1:]
        addi_len = len(input[i]) - len(sub)
        max2_index = sub.index(max(sub)) + addi_len

        max_num = int(input[i][max_index] + input[i][max2_index])

        count+=max_num

print(count)