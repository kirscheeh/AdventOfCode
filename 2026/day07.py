import re 

with open("inputs/2026/day07.txt", "r") as stream:
    data = stream.read().splitlines()

pattern_absolute_location = re.compile("([A-Z]{1,}) is at ([0-9]{1,}),([0-9]{1,})")
pattern_relative_location = re.compile("([A-Z]{1,}) is ([+-])([0-9]{1,}),([+-])([0-9]{1,}) from ([A-Z]{1,})")
pattern_between = re.compile("([A-Z]{1,}) is between ([A-Z]{1,}) and ([A-Z]{1,})")
positions = {}

instructions = data.copy()

while instructions:
    data = instructions.copy()
    if "SGN" in positions:
        break
    for line in data:
        if (match:=pattern_absolute_location.match(line)):
            location, x, y = match.groups()
            positions[location] = (int(x), int(y))
        elif (match:=pattern_relative_location.match(line)):
            location, sign_x, x, sign_y, y, point = match.groups()
            if point in positions:
                point_x, point_y = positions[point]
                pos_x =  point_x + int(x) if sign_x == "+" else point_x - int(x)
                pos_y =  point_y + int(y) if sign_y == "+" else point_y - int(y)

                positions[location] = (pos_x, pos_y)
            else:
                match = None
        elif (match:=pattern_between.match(line)):
            location, ref_1, ref_2 = match.groups()
            if ref_1 in positions and ref_2 in positions:
                x1, y1 = positions[ref_1]
                x2, y2 = positions[ref_2]
                pos_x = int((x1+x2)/2)
                pos_y = int((y1+y2)/2)
                positions[location] = (pos_x, pos_y)
            else:
                match = None
                
        if match:
            instructions.remove(line)

    print(len(data), data)
print(positions.get("SGN"))