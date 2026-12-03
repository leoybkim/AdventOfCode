from utils.input_reader import read_file
from collections import defaultdict


WAYPOINT = "roygbv"
WAYPOINT_MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def calculate_distance(data: str):
    i = 0
    program = list(data.strip())
    dist = 0
    for p in program:
        if WAYPOINT_MAP[p] <= i:
            dist += len(WAYPOINT) - (i - WAYPOINT_MAP[p])
        elif WAYPOINT_MAP[p] == i:
            dist += WAYPOINT_MAP[p]
        else:
            dist += (WAYPOINT_MAP[p] - i)
 
        i = WAYPOINT_MAP[p]
        
    return dist

def maximize_distance(data: str):
    # tally the instructions in program
    tally = defaultdict(lambda : 1)
    program = list(data.strip())
    dist = 0
    for p in program:
        if p in tally:
            tally[p] += 1
        else:
            tally[p]

    # s is the initial waypoint colour
    s = "r"


    unique = len(tally) # get the unique colour presented in the program
    si = WAYPOINT_MAP[s]
    #dist += len(WAYPOINT) * tally[s] if si == 0 else (WAYPOINT_MAP[s] + len(WAYPOINT) * (tally[s] - 1))

    dist += len(WAYPOINT) * tally[s]
    del tally[s]
    while tally:
        si = WAYPOINT_MAP[s]
        ni = (si + 5) % 6
        n = WAYPOINT[ni]

        while n not in tally:
            # if n was not found, find the next furthest candidate
            ni -= 1
            if ni <= 0: 
                raise RuntimeError("next furthest candidate calculation failed")
            n = WAYPOINT[ni]


        dist += ((ni - si if ni > si else (len(WAYPOINT) - (si - ni))) + (tally[n] - 1) * len(WAYPOINT))
        del tally[n]
        s = n
        
    
    return dist
        

if __name__ == "__main__":
    file = read_file("2026/day02/inputs/input.txt")
    print(f"The robot travelled: {calculate_distance(file)} distance")
    print(f"The robot would travel: {maximize_distance(file)} if program was rearranged")
