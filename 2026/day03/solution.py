from collections import defaultdict
from utils.input_reader import read_file

def parse_map(data: str) -> list:
    m = []
    lines = data.split("\n")
    for line in lines:
        m.append(list(line))
    return m


def count_squares(m: list, rotate=False) -> int:

    m = parse_map(m)

    count = 0 
    # create a lookup table so that we can easily locate trees at row R or column C 
    lookup_row = defaultdict(list)
    lookup_col = defaultdict(list)
    for r, row in enumerate(m):
        row_trees = [] # stores indices of all the trees at this row
        for c, val in enumerate(row):
            if val == "#":
               row_trees.append(c)
               lookup_col[c].append(r)
               
        lookup_row[r] = row_trees

    #print(f"lookup_row: {lookup_row}\n") 
    #print(f"lookup_col: {lookup_col}\n") 
    for r, row in enumerate(m):
        for c, legend in enumerate(row):
            if legend == "#":
                # figure out if this can create a square using it as a bottom right point           
                if r > 0 and c > 0:
                    # cannot create a square if the bottom right corner is on the first row or the first column 

                    # now check how many trees exist in the same row and column that can form a side
                    for tree in lookup_row[r]:
                        if tree < c:
                            for tree2 in lookup_col[c]:
                                # if equal lengths and there exists the oppposite vertex
                                #print(f"r: {r} and c: {c};; tree: {tree} and tree2: {tree2}")
                                #if (r-tree2) == (c-tree):
                                    #print(f"r-tree2: {r-tree2} and c-tree: {c-tree}")
                                if (r - tree2) == (c - tree) and 0 <= (r-tree2) <= len(m) and 0<= (c-tree) <= len(m[0]) and m[tree2][tree] == "#":
                                    count += 1

                    if rotate:
                        # again anchoring at the bottom most vertex, look for any trees above and left of the anchor, if exist, find equivalent distanced vertex on the top right, and then final vertex

                        for rd in range(0, r):
                            for tree in lookup_row[rd]:
                                distx = r-rd
                                disty = c-tree
                                #print(f"distx: {distx} and disty:{disty} and r: {r} and c: {c} and tree: {tree}\n")
                                if distx >= 0 and disty >=0 and c + distx < len(m[0]) and r - disty >= 0 and m[r-disty][c+distx] == "#" and 0<=(r-disty-distx)<len(m) and 0<=(c+distx-disty)<len(m[0]) and m[r-disty-distx][c+distx-disty] == "#" and (r-disty != r-disty-distx and c+distx != c+distx-disty):
                                    count += 1


    return count


if __name__ == "__main__":
    file = read_file("2026/day03/inputs/input.txt")
    print(f"Number of squares in the map: {count_squares(file)}")
    print(f"Number of squares including rotated squares: {count_squares(file, rotate=True)}")
