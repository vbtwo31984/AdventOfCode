"""
Advent of Code 2026 - Day 5: Rhythmic Factory
https://adventofcode.com/2026/day/5
"""
import re
from collections.abc import Callable

from src.utils.input_reader import InputReader

Button = Callable[[int], int]


class Day05:
    """Solution for Day 5 of Advent of Code 2026."""

    def __init__(self, input_file: str = None):
        """
        Initialize the solution.

        Args:
            input_file: Path to a specific input file
        """
        self.input_reader = InputReader(input_file, year=2026, day=5)
        self.data = self.input_reader.read_lines()

    @staticmethod
    def _make_button(token: str) -> Button:
        """
        Turn one button label like "[*7]" into a function display -> display.

        Each lambda is created in its own call, so it captures its own
        k / a / b / d (building them in a loop would late-bind to the last one).
        Keeping the display as an int handles the edge cases for free:
        appending to 0 gives d, backspace on one digit gives 0, and
        str(0).replace("0", "9") gives 9.
        """
        label = token.strip("[]")
        if label == "oct": # change to octal
            return lambda n: int(oct(n)[2:])
        if label == "bksp": # backspace
            return lambda n: n // 10
        if m := re.fullmatch(r"(\d)->(\d)", label): # ex: [1->9], change all 1s to 9s
            a, b = m.groups()
            return lambda n: int(str(n).replace(a, b))
        if label.startswith("*"): # ex: [*2], multiply by 2
            k = int(label[1:])
            return lambda n: n * k
        if label.startswith("/"): # ex: [/3], divide by 3, floored
            k = int(label[1:])
            return lambda n: n // k
        d = int(label) # just a number, append
        return lambda n: n * 10 + d

    def _buttons(self) -> list[Button]:
        """Parse every [..] token in the input into a button function."""
        return [self._make_button(t) for t in re.findall(r"\[[^\]]+\]", " ".join(self.data))]

    def _reachable(self, presses: int) -> set[int]:
        """
        All distinct displays reachable from 0 in at most `presses` presses.

        Layered BFS over display values: only values seen for the first time
        are expanded in the next layer. Anything already seen was reachable in
        fewer presses, so its successors are already covered.
        """
        buttons = self._buttons()
        seen, frontier = {0}, {0}
        for _ in range(presses):
            frontier = {press(n) for n in frontier for press in buttons} - seen
            seen |= frontier
        return seen

    def solve_part1(self) -> int:
        """
        Solve part 1: sum of every distinct number reachable in at most 3 presses.

        Returns:
            Solution for part 1
        """
        return sum(self._reachable(3))

    def _reachableDigits(self, digits: int) -> set [int]:
        """
        All distinct displays reachable from 0 with at most `digits` digits.
        """
        buttons = self._buttons()
        seen, frontier = {0}, {0}
        limit = 10 ** digits  # at most `digits` digits <=> value < 10**digits
        while(len(frontier) > 0):
            frontier = {m for n in frontier for press in buttons
                        if (m := press(n)) < limit} - seen
            seen |= frontier
        return seen

    def solve_part2(self) -> int:
        """
        Solve part 2: sub of every distinct number reachable in any number of presses with at most 4 digits.

        Returns:
            Solution for part 2
        """
        return sum(self._reachableDigits(4))


if __name__ == "__main__":
    day = Day05()
    print(f"Part 1: {day.solve_part1()}")
    print(f"Part 2: {day.solve_part2()}")
