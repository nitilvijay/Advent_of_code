input_val = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
input_list = input_val.split(",")

invalid = 0

for i in input_list:
    l = i.split("-")
    
    num1 = int(l[0])
    num2 = int(l[1])

    for j in range(num1, num2+1):

        temp = str(j)
        
        index = temp.find(temp[0],1)

        if index!=-1:
            sub = temp[0:index]
            count = temp.count(sub)

            if count*len(sub) == len(temp):
                invalid+=int(temp)

print(invalid)
        
