l = "bvobbvbvbrrvvoorrrvbvvbvvgvvogbgvgobrooorbvobbvvrvvrorgorbvovvgorvbbvbrbvovvrorbgvvvbvoboggovogrgvovbvgovrrbgbrborovvbgbobbovvrbgggbvorvvvvbbooovrbbvovvvgvboovbvovvvbrbovrvrbvvgogobvobbbvovovobovgrbrrvbovogvrbggbrvgrbobgvoovvbovbvvvvobbooorbbrovrbgvvrvrorgovgbvvoroorbvrgoggrrgobvvvbogbvvorovvrroooorgovgrvvovbvbvborrvobvbvbgvovrorbrggvbgvvogovovrbrvbovbvvbbbvvggvobvbvgrbbbgvbgbgvgvvbrbgvvrvorvooobboggrvgoovvvobgvvbvrvvbbbobovbobbovbovvovvrogoovvobborrbborbrobbbbggrorrrgvbvooogvvvvovvvvgbobrrvbbbgbbgbgbovbvvvobvovorbooobrbvbbovvbbbovbrvrgvbovrobgbroovrrogrrbgrbobovbvogoogvvvogorvvvgovovbrbvbrvvrrrogbovooogbgvvovvvvbogorgvovvvogoobobvvogbroobvovobobbvvbobrbovgogovrrbrgvrbggbvbbovooobovrvvvbgbvovvoobbgbvgbororvobbrobgovobvbbvvvvvogbvvvorbvrggovvovbbgvrvbrbbbboorooobbbgrvobvbvbrbgvvgbrrvbovoovvrrobrvggbborvbvbvoobgvvvborbvvrvorogbovoroorobrvvoogovobogvoogvbvbvvbbvgogvgrorgovbobbgoobbobbgrvgoorvbgvbrrvovovgvbvrrrgbovoobvvbbgobbrogoorrrbovggvvrvrbbbbrrvbvoovbvrvrrvogvrvbrrvovbobrvbvvrvvrggvbvogovvbrbvbobvvobrbogorgobbovoboorbrvogobrooobo"
colors = "roygbv"
d = {"r":[6,1,2,3,4,5], "o":[5,6,1,2,3,4], "y":[4,5,6,1,2,3], "g":[3,4,5,6,1,2], "b":[2,3,4,5,6,1], "v":[1,2,3,4,5,6]}

dist = 0

freq = {"r":0, "o":0, "g":0, "b":0, "v":0}

for i in l:
    freq[i] += 1

cur = "r"
max_num = 0
max_color = ""
remaining = list(colors)


def remove_col(color):
    idx = remaining.index(color)
    for i in d:
        d[i].pop(idx)
    remaining.pop(idx)

while freq:
    max_num = 0

    for i in freq:
        if d[cur][remaining.index(i)] > max_num:
            max_num = d[cur][remaining.index(i)]
            max_color = i

    print(max_color)

    dist += freq[max_color]*d[cur][remaining.index(max_color)]
    del freq[max_color]
    remove_col(max_color)

    print(d)
    cur = max_color

print(dist)
