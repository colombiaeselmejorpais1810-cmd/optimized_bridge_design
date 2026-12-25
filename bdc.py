
# bdc.py: read a Bridge Designer .bdc file (fixed-width numbers), so his program can check the
# bridge he drew in Bridge Designer.


def read_bdc(text):
    pos = 0

    def num(width):
        nonlocal pos
        v = int(text[pos:pos + width])
        pos += width
        return v

    num(4)                      # year
    num(10)                     # site code
    nj = num(2)
    nm = num(3)
    joints = []
    for _ in range(nj):
        joints.append((num(3) * 0.25, num(3) * 0.25))
    members = []
    for _ in range(nm):
        a, b, mat, sec, size = num(2), num(2), num(1), num(1), num(2)
        members.append((a - 1, b - 1, mat, sec, size))   # the file counts joints from 1
    return joints, members
