l = "bvobbvbvbrrvvoorrrvbvvbvvgvvogbgvgobrooorbvobbvvrvvrorgorbvovvgorvbbvbrbvovvrorbgvvvbvoboggovogrgvovbvgovrrbgbrborovvbgbobbovvrbgggbvorvvvvbbooovrbbvovvvgvboovbvovvvbrbovrvrbvvgogobvobbbvovovobovgrbrrvbovogvrbggbrvgrbobgvoovvbovbvvvvobbooorbbrovrbgvvrvrorgovgbvvoroorbvrgoggrrgobvvvbogbvvorovvrroooorgovgrvvovbvbvborrvobvbvbgvovrorbrggvbgvvogovovrbrvbovbvvbbbvvggvobvbvgrbbbgvbgbgvgvvbrbgvvrvorvooobboggrvgoovvvobgvvbvrvvbbbobovbobbovbovvovvrogoovvobborrbborbrobbbbggrorrrgvbvooogvvvvovvvvgbobrrvbbbgbbgbgbovbvvvobvovorbooobrbvbbovvbbbovbrvrgvbovrobgbroovrrogrrbgrbobovbvogoogvvvogorvvvgovovbrbvbrvvrrrogbovooogbgvvovvvvbogorgvovvvogoobobvvogbroobvovobobbvvbobrbovgogovrrbrgvrbggbvbbovooobovrvvvbgbvovvoobbgbvgbororvobbrobgovobvbbvvvvvogbvvvorbvrggovvovbbgvrvbrbbbboorooobbbgrvobvbvbrbgvvgbrrvbovoovvrrobrvggbborvbvbvoobgvvvborbvvrvorogbovoroorobrvvoogovobogvoogvbvbvvbbvgogvgrorgovbobbgoobbobbgrvgoorvbgvbrrvovovgvbvrrrgbovoobvvbbgobbrogoorrrbovggvvrvrbbbbrrvbvoovbvrvrrvogvrvbrrvovbobrvbvvrvvrggvbvogovvbrbvbobvvobrbogorgobbovoboorbrvogobrooobo"
str = "roygbv"

d = {"r":[6,1,2,3,4,5], "o":[5,6,1,2,3,4], "y":[4,5,6,1,2,3], "g":[3,4,5,6,1,2], "b":[2,3,4,5,6,1], "v":[1,2,3,4,5,6]}

cur = "r"
dist = 0
for i in l:
    dist += d[cur][str.index(i)]
    cur = i
print(dist)