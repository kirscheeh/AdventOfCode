from itertools import permutations

barcodes = open("inputs/2026/day04.txt", "r").read().splitlines()

def find_instruct(barcode: str) -> int:
    if len(set(barcode) - {"?"}) == 1:
        return 1

    if len(set(barcode)) == 1 and list(set(barcode))[0] == "?":
        return 1

    # check all other permutations
    instructions = 1
    for i in range(1, len(barcode)+1):
        for pos in range(len(barcode)):

            tmp = barcode[pos::i]

            if len(set(tmp) - {"?"}) > 1:
                break 
            
        else:
            return instructions
        instructions += 1
        
print('Result 1:', sum(find_instruct(barcode) for barcode in barcodes))
print('Result 2:', find_instruct("".join(barcodes)))
