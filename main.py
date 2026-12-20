import os


def main():
    names = [name for name in os.listdir("/input") if name.endswith(".in")]
    names.sort()
    input_name = names[0]
    case_id = input_name[:-3]

    with open(os.path.join("/input", input_name), "rb") as handle:
        data = handle.read()

    # Parity of a decimal integer is decided by its final digit alone;
    # a leading minus sign does not change it, and 0 ends in an even
    # digit. Odd tokens therefore never need parsing, however long
    # they are, while even tokens go through exact int() conversion.
    total = 0
    for token in data.split():
        if token[-1] in b"02468":
            value = int(token)
            total += value * value

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", case_id + ".out"), "wb") as handle:
        handle.write(str(total).encode("ascii"))
        handle.write(b"\n")


if __name__ == "__main__":
    main()
