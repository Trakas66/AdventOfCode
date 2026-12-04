filename = "../input.txt"

with open(filename, "r") as file:
    barcodes = file.readlines()
    barcodes = [code.strip() for code in barcodes]

instructions = 0
for code in barcodes:
    l = len(code)
    for i in range(1, l+1):
        valid = True
        seq = list(code[:i])
        code_r = code[i:]
        for j in range(len(code_r)):
            seq_pos = j % i
            if code_r[j] == '?' or code_r[j] == seq[seq_pos]:
                continue
            if seq[seq_pos] == '?':
                seq[seq_pos] = code_r[j]
                continue
            valid = False
            break
        if valid:
            instructions += i
            break
        

print(instructions)