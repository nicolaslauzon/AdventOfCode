from utils.aoc_utils import AOCDay


class Day3(AOCDay):
    def common(self):
        self.matrix_length = len(self.inputData)
        return 0

    def part1(self):
        square_count = 0

        for square_size in range(1, self.matrix_length):
            for i in range(self.matrix_length - square_size):
                for j in range(self.matrix_length - square_size):
                    square_to_check = [
                        [i, j],
                        [i, square_size + j],
                        [square_size + i, j],
                        [square_size + i, square_size + j],
                    ]

                    square_ok = True
                    for x, y in square_to_check:
                        if self.inputData[x][y] != "#":
                            square_ok = False
                            break

                    if square_ok:
                        square_count += 1

        return square_count

    def part2(self):
        square_count = 0

        for square_size in range(1, self.matrix_length):
            for i in range(self.matrix_length - square_size):
                for j in range(self.matrix_length - square_size):
                    for r in range(square_size):
                        square_to_check = [
                            [i, j + r],
                            [i + r, square_size + j],
                            [square_size + i - r, j],
                            [square_size + i, square_size + j - r],
                        ]

                        square_ok = True
                        for x, y in square_to_check:
                            if self.inputData[x][y] != "#":
                                square_ok = False
                                break

                        if square_ok:
                            square_count += 1

        return square_count
