from utils.aoc_utils import AOCDay
import numpy as np
import itertools


def parse_barcode_with_instructions(barcode: str, instructions: tuple[str]):
    for i, val in enumerate(barcode):
        curr_instruction = instructions[i % len(instructions)]

        if val is not "?" and val is not curr_instruction:
            return False
    return True


class Day4(AOCDay):
    def common(self):
        self.characters = ["r", "o", "y", "g", "b", "v"]
        # self.inputData = [
        #     "rgbrgbrgbr",
        #     "?rv",
        #     "o??v???y",
        #     "??bg?v??",
        #     "??b?????",
        #     "???",
        # ]
        # self.inputData = [
        #     "rro??",
        #     "?g",
        #     "?g???",
        #     "??r?????",
        #     "??g?",
        #     "??",
        #     "yy?v?o",
        #     "???v",
        #     "b?g??",
        #     "?y??v?or",
        #     "????r?o",
        #     "??",
        #     "?????",
        #     "?r??v?r",
        # ]
        return 0

    def part1(self):
        min_instructions_list = []
        for barcode in self.inputData:
            min_instruction_for_current_barcode = None

            for instruction_count in range(1, len(barcode) + 1):

                for instructions in itertools.product(
                    self.characters, repeat=instruction_count
                ):
                    instruction_parsed = parse_barcode_with_instructions(
                        barcode, instructions
                    )

                    if instruction_parsed:
                        min_instruction_for_current_barcode = instruction_count
                        break
                if min_instruction_for_current_barcode != None:
                    break
            min_instructions_list.append(min_instruction_for_current_barcode)

        return sum(min_instructions_list)

    def part2(self):
        barcode = "".join(self.inputData)

        for chunk_len in range(1, len(barcode) + 1):
            chunks = [
                barcode[i : i + chunk_len] for i in range(0, len(barcode), chunk_len)
            ]

            chunks[-1] = chunks[-1] + "?" * (chunk_len - len(chunks[-1]))

            chars = np.array([list(word) for word in chunks])

            found_it = True
            for i in range(chars.shape[1]):
                if len(set(chars[:, i])) > 2:
                    found_it = False
            if found_it == True:
                return chunk_len
