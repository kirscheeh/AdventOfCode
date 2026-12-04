
inp = "inputs/2026/day03.txt"

with open(inp) as f:
    content = f.read().splitlines()

trees = set()

for row, line in enumerate(content):
    for gollum, space in enumerate(line):
        if space == '#':
            trees.add((row, gollum))

squares = 0
visited = []

trees = sorted(trees)
for row, gollum in trees:
    for index in range(1, max(len(content)-row, len(content)-gollum)):
                
        if (row+index, gollum) in trees and (row+index, gollum+index) in trees and (row, gollum+index) in trees:
            square = sorted([(row, index), (row+index, gollum), (row+index, gollum+index), (row, gollum+index)])

            if square not in visited:
                squares +=1
                visited.append(square)

print("Result 1", squares)

squares = 0
visited = []
trees = sorted(trees)

for row, gollum in trees:
    for index in range(1, max(len(content)-row, len(content)-gollum)):
        for shift in range(0, max(len(content)-row, len(content)-gollum)):

            # links oben: row, gollum
            # links unten row+index, gollum-index2
            # rechts unten, row+index+index2, gollum + index - index2
            # rechts oben, row-index2, gollum+index
            if (row+shift, gollum+index) in trees and (row+index, gollum-shift) in trees and (row+index+shift, gollum+index-shift) in trees:
                square = sorted([(row, index), (row+shift, gollum+index), (row+index, gollum-shift), (row+index+shift, gollum+index-shift)])

                if square not in visited:
                    squares +=1
                    visited.append(square)

print("Result 2", squares)
