import re

buttons = open("inputs/2026/day05.txt").read().split()
result = {level:set() for level in range(20)}

result[0].add(0)
level = 1
while True:
    for index, button in enumerate(buttons):
        button = button[1:-1]
        for start in result[level-1]:
            if len(button) == 1:
                if len(str(start)) == 0:
                    item = button
                else:
                    item = int(str(start)+str(button))
            elif button.startswith("*"):
                number = int(button[1:])
                item = int(start) * number
            elif button.startswith("/"):
                number = int(button[1:])
                item = int(int(start) / number)
            elif "->" in button:
                first, last = button.split("->")
                item = int(str(start).replace(first, last))
            elif button == "oct":
                item = int(oct(int(start))[2:])
            elif button == "bksp":
                if len(str(start)) == 1:
                    item = 0
                else:
                    item = int(str(start)[:-1])

            if len(str(item)) <= 4:
                result[level].add(item)
    if sum(result[level]) == sum(result[level-1]):
        print("Result 2", sum(result[level]))
        break
    if level == 3:
        print("Result 1", sum(result[level]))
    level +=1


    
