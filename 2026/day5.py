import itertools
from collections import deque
from os import wait
from utils.aoc_utils import AOCDay
from copy import deepcopy


def patch_part_two(action, number):
    new_number = action(number)
    if len(str(new_number)) > 4:
        return number
    return new_number


# [A]
def append(value: int, to_append: int):
    return value * 10 + to_append


# [*A]
def multiply(value: int, factor: int):
    return value * factor


# [/A]
def divide(value: int, factor: int):
    return value // factor


# [A->B]
def swap_instances(value: int, to_swap: int, new_number: int):
    new_value = ""
    for i in str(value):
        if int(i) == to_swap:
            new_value = new_value + str(new_number)
        else:
            new_value = new_value + i

    return int(new_value)


# [oct]
def octal(value: int):
    return int(oct(value)[2:])


# [bksp]
def backspace(value: int):
    ret = str(value)[:-1]
    if ret == "":
        return 0

    return int(ret)


def parse_actions(actions_txt):
    actions = []
    for action in actions_txt:
        if action[0] == "[" and action[2] == "]":
            actions.append(lambda val, to_append=int(action[1]): append(val, to_append))
        elif action[1] == "*":
            actions.append(lambda val, factor=int(action[2]): multiply(val, factor))
        elif action[1] == "/":
            actions.append(lambda val, factor=int(action[2]): divide(val, factor))
        elif action[2] == "-":
            actions.append(
                lambda val, to_swap=int(action[1]), new_number=int(
                    action[4]
                ): swap_instances(val, to_swap, new_number)
            )
        elif action == "[oct]":
            actions.append(lambda val: octal(int(val)))
        elif action == "[bksp]":
            actions.append(lambda val: backspace(int(val)))
    return actions


class Node:
    def __init__(self, value):
        self.value = value
        self.children = []

    def add(self, action, numbers_out: set):
        child_value = action(self.value)
        if len(str(child_value)) > 4 or child_value in numbers_out:
            return None

        numbers_out.add(child_value)
        child = Node(child_value)
        self.children.append(child)
        return child


def part2_recursion(node, actions, numbers_out):
    nodes_to_process = deque([node])
    while len(nodes_to_process) > 0:
        current_node = nodes_to_process[0]
        for action in actions:
            new_node = current_node.add(action, numbers_out)
            if new_node != None:
                nodes_to_process.append(new_node)
        nodes_to_process.popleft()
    return


class Day5(AOCDay):
    def common(self):
        return 0

    def part1(self):
        # self.inputData[0] = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        actions_txt = self.inputData[0].split()
        actions = parse_actions(actions_txt)

        numbers_out = set()
        for L in range(4):
            for subset in itertools.product(actions, repeat=L):
                number = 0
                for i in subset:
                    number = i(number)
                numbers_out.add(number)

        return sum(numbers_out)

    def part2(self):
        # self.inputData[0] = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        actions_txt = self.inputData[0].split()
        actions = parse_actions(actions_txt)

        zero_node = Node(0)
        numbers_out = set([0])
        part2_recursion(zero_node, actions, numbers_out)

        return sum(numbers_out)
