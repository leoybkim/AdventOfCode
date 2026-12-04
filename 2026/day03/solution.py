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
    R = len(m)
    C = len(m[0])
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

    for r, row in enumerate(m):
        for c, legend in enumerate(row):
            if legend == "#":
                # figure out if this can create a square using it as the bottom right vertex
                if r > 0 and c > 0:
                    # cannot create a square if the bottom right vertex is on the first row or the first column 

                    # check how many trees exist in the same row and column that can form a side
                    for ct in lookup_row[r]:
                        if ct < c:
                            for ct2 in lookup_col[c]:
                                # square if equal lengths and there exists the oppposite vertex
                                count += (r-ct2) == (c-ct) and 0 <= (r-ct2) <= R and 0 <= (c-ct) <= C and m[ct2][ct] == "#"

                    if rotate:
                        # anchor at the bottom most vertex 
                        # look for any trees above and left of the anchor, if exist, find equivalent distanced top right most vertex and top most vertex
                        # eliminate double counting by comparing if the vertices land on the same row or column 

                        for rd in range(0, r):
                            for ct in lookup_row[rd]:
                                dx = r-rd
                                dy = c-ct
                                count += dx >= 0 and dy >=0 and c+dx < C and r-dy >= 0 and m[r-dy][c+dx] == "#" and 0 <= (r-dy-dx) < R and 0 <= (c+dx-dy) < C and m[r-dy-dx][c+dx-dy] == "#" and (r-dy != r-dy-dx and c+dx != c+dx-dy)


    return count


if __name__ == "__main__":
    file = read_file("2026/day03/inputs/input.txt")
    print(f"Number of squares in the map: {count_squares(file)}")
    print(f"Number of squares including rotated squares: {count_squares(file, rotate=True)}")
