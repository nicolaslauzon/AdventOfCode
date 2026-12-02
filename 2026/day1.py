from utils.aoc_utils import AOCDay
import math


example = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


class Day1(AOCDay):
    def common(self):
        return 0

    def part1(self):
        occurences = {}
        for i in self.inputData:
            occurences[i] = int(occurences.get(i, 0)) + 1

        asc = [int(k) for k, v in sorted(occurences.items(), key=lambda item: item[1])]
        return math.prod(asc[-3:])

    def part2(self):
        occurences = {}
        for i in self.inputData:
            occurences[i] = int(occurences.get(i, 0)) + 1

        asc = [int(k) for k, v in sorted(occurences.items(), key=lambda item: item[1])]
        return math.prod(asc[:3])
