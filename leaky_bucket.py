import random, time

packets = [random.randint(1, 5)*10 for _ in range(10)]
print("Packets: ",packets)

o_rate = int(input("Output Rate: "))
b_size = int(input("Bucket Size: "))
rem = 0

for p in packets:
    if p + rem > b_size:
        print(f"Packet {p}B is rejected ({'Exceeds Bucket Size' if p > b_size else 'Bucket is full'})")
    else:
        rem += p
        p_time = random.randint(1,3)*10

        print(f"Incoming: {p}B | Buffered: {rem}B | Time: {p_time}")

        for clk in range (10, p_time + 1, 10):
            time.sleep(1)
            if rem > 0:
                tx = min(rem, o_rate)
                rem -= tx
                print(f"Transmitted: {tx} | Remaining: {rem}")
            else:
                print(f"Time Left: {p_time - clk} | No Packet Left")