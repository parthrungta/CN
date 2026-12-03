def crc(data, poly, mode):
    op = list(data)

    if mode == 1:
        op.extend(["0"] * (len(poly)-1))

    for i in range(len(op) - len(poly) + 1):
        if op[i] == "1":
            for j in range(len(poly)):
                op[i+j] = "0" if op[i+j] == poly[j] else "1"

    return "".join(op)

poly = "10001000000100001"
ip = input("Enter the data in Binary:\n")
rem = crc(ip , poly, 1)[len(ip) :]

transmitted = ip + rem

print("Transmitted Message :",transmitted)

recv = input("Enter the received message:\n")

check = crc(recv, poly, 0)

if "1" not in check:
    print("No Error")
else:
    print("Error in data transmission")