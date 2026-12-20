import os

_MAXC = 32
_PAIR = []
for _b in range(97, 123):
    _ch = bytes((_b,))
    _PAIR.append([b""] + [_ch + str(_c).encode() for _c in range(1, _MAXC + 1)])


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    name = None
    for n in os.listdir(in_dir):
        if n.endswith(".in"):
            name = n
            break
    file_id = name[:-3]

    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    # strip trailing CR/LF without repeated slice-copies
    end = len(data)
    while end > 0 and data[end - 1] in (10, 13):
        end -= 1
    if end != len(data):
        data = data[:end]

    n = len(data)

    if n == 0:
        result = b""
    elif n == 1:
        result = data + b"1"
    else:
        first = data[0]
        # cheap O(1) pre-guard before the O(n)-allocating full-buffer check
        if data[1] == first and data[-1] == first and data == bytes((first,)) * n:
            result = bytes((first,)) + str(n).encode()
        else:
            table = _PAIR
            maxc = _MAXC
            out_parts = []
            append = out_parts.append
            prev = first
            cnt = 1
            for b in data[1:]:
                if b == prev:
                    cnt += 1
                else:
                    if cnt <= maxc:
                        append(table[prev - 97][cnt])
                    else:
                        append(bytes((prev,)) + str(cnt).encode())
                    prev = b
                    cnt = 1
            if cnt <= maxc:
                append(table[prev - 97][cnt])
            else:
                append(bytes((prev,)) + str(cnt).encode())
            result = b"".join(out_parts)

    with open(os.path.join(out_dir, file_id + ".out"), "wb") as f:
        f.write(result)


main()
