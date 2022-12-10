#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint
from anytree import Node, RenderTree, PreOrderIter, PostOrderIter


def path2tree(pathdir, root, size=None):
    curr = root
    for level in Path(pathdir).parts[1:]:
        children = {child.name: child for child in curr.children}
        if level in children:
            curr = children[level]
        else:
            curr = Node(level, parent=curr, size=None)
    curr.size = size
    return curr


# e = path2tree("/a/b/c/d/e", root, 5)

# print(RenderTree(root))

with (Path(__file__).parent / "input.txt").open() as fh:
    data = "".join(line for line in fh)

pwd = Path("/")
root = Node("root", size=None)
for command_line in data.split("$"):
    cmdarr = command_line.strip().split("\n")
    cmd = cmdarr[0].strip()
    results = cmdarr[1:]
    # print(cmd)
    if cmd.startswith("cd "):
        newdir = cmd.split()[1]
        pwd = (pwd / newdir).resolve()
        # print(f"cd to {pwd}")
    elif cmd.startswith("ls"):
        for line in results:
            size, name = line.split()
            if size.isnumeric():
                path2tree(pwd / name, root, int(size))
            elif size.startswith("dir"):
                path2tree(pwd / name, root)

# print(RenderTree(root))

dirsize = []
for n in PreOrderIter(root):
    if not n.size:
        total = sum(i.size for i in PostOrderIter(n) if i.size)
        dirsize.append((total, n.name))

# pprint(dirsize[-5:])

ans = sum(s for s, n in dirsize if s <= 100000)
print(f"part1 = {ans}")

dirsize.sort()

total = 70000000
upgrade = 30000000
used = dirsize[-1][0]
free = total - used
needed = upgrade - free

print(f"{total=}  {upgrade=}   {used=}   {free=}  {needed=}")

ans2 = [s for s, n in dirsize if s > needed][0]
print(f"part2 = {ans2}")
