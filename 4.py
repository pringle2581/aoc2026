def invalid(barcode, length):
    for i in range(length):
        if len(set(barcode[i::length]).difference('?')) > 1:
            return True

def getlen(barcode):
    for length in range(1, len(barcode) + 1):
        if not invalid(barcode, length):
            return length

barcodes = open("./input/4").read().splitlines()
print("Part 1:", sum(getlen(b) for b in barcodes))
print("Part 2:", getlen(''.join(barcodes)))