from utils.input_reader import read_file
from collections import defaultdict

def sort_input(data: str) -> list[tuple(int, int)]:
    nums = data.splitlines()
    lookup = defaultdict(lambda : 1)
    for n in nums:
        if int(n) in lookup:
            lookup[int(n)] += 1
        else:
            lookup[int(n)] # intialize default value of 1
    
    sorted_lookup = sorted(lookup.items(), key=lambda item: item[1], reverse=True)
    return sorted_lookup

def mult_common(data: str):
    sorted_lookup = sort_input(data) 

    answer = sorted_lookup[0][0] * sorted_lookup[1][0] * sorted_lookup[2][0]
    return answer


def mult_least_common(data: str):
    sorted_lookup = sort_input(data)

    answer = sorted_lookup[-1][0] * sorted_lookup[-2][0] * sorted_lookup[-3][0]
    return answer

if __name__ == "__main__":
    file = read_file("2026/day01/inputs/input.txt")
    print(f"Multiplication of three most common IDs is: {mult_common(file)}")
    print(f"Multiplication of three least common IDs is: {mult_least_common(file)}")
