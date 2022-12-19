class RangeSet:
    def __init__(self, start, end):
        self.ranges = [(start, end)]

    def add_range(self, start, end):
        self.ranges.append((start, end))
        self.ranges.sort()

        tmp = [self.ranges[0]]
        for s, e in self.ranges[1:]:
            cs, ce = tmp[-1]
            if s <= ce:
                tmp[-1] = (cs, e)
            else:
                tmp.append((s, e))

        self.ranges = tmp

    def remove_range(self, start, end):
        tmp = []
        for s, e in self.ranges:  # new range to remove is []  existing is ()
            if end < s or start > e:
                tmp.append((s, e))  # out of bounds, no overlap     [1 - 5]  (10 -20)
                print(f"{start},{end},{s},{e}  no overlay {tmp[-1]}")
            elif start <= s and end >= e:
                print(f"{start},{end},{s},{e} total coverage")
                continue  # total coverage              [ 1   (4 - 8)   10 ]
            elif start > s and end < e:
                tmp.append((s, start - 1))  # inside, break in two   (1    [4 - 8]   10)
                tmp.append((end + 1, e))
                print(f"{start},{end},{s},{e} break inside  {tmp[-2:]}")
            elif start < e:
                tmp.append((s, start + 1))  # trim the end    ( 1   [3    8)    10]
                print(f"{start},{end},{s},{e} trim end   {tmp[-1]}")
            elif end > s:
                tmp.append((end + 1, e))  # trim the beginning    [ 1   (3    8]    10)
                print(f"{start},{end},{s},{e} trim beginning   {tmp[-1]} ")
        self.ranges = tmp

    def __str__(self):
        return "RangeSet(" + (",".join(f"{s}-{e}" for s, e in self.ranges)) + ")"


r = RangeSet(1, 8)

r.add_range(11, 13)
r.add_range(20, 35)

print(r)
r.remove_range(3, 23)
print(r)
