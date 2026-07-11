import pprint


addr_to_data: dict[str, str] = {}


with open("romfs.log", "r") as f:
    for line in f:
        words = [word.strip() for word in line.split(None, 1)]
        if len(words) == 0:
            continue
        addr = words[0]

        is_opening = len(words) > 1
        if is_opening:
            data = words[1]
            if addr in addr_to_data:
                print(
                    f"Error: allocating ({addr}: {repr(data)}) over {repr(addr_to_data[addr])}!"
                )
            addr_to_data[addr] = data
        else:
            if addr not in addr_to_data:
                print(f"Error: freeing missing {addr}!")
            else:
                del addr_to_data[addr]

if len(addr_to_data) > 0:
    print("Leaked:")
    pprint.pp(addr_to_data)
