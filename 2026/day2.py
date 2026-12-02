from utils.aoc_utils import AOCDay

mapping = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

sort_order = {
    "r": 0,
    "v": 1,
    "b": 2,
    "g": 3,
    "y": 4,
    "o": 5,
}


def distance_travelled_from_program(program):
    distance_travelled = 0
    last_letter = "r"
    for letter in program:
        increment = (mapping[letter] - mapping[last_letter]) % 6
        if increment == 0:
            increment = 6
        distance_travelled += increment
        last_letter = letter

    return distance_travelled


class Day2(AOCDay):
    def common(self):
        return 0

    def part1(self):
        return distance_travelled_from_program(self.inputData[0])

    def part2(self):
        data_to_sort = [*self.inputData[0]]
        # data_to_sort = [*"vrvbvg"]

        data_to_sort.sort(key=lambda x: sort_order[x])

        print(data_to_sort)

        return distance_travelled_from_program(data_to_sort)
