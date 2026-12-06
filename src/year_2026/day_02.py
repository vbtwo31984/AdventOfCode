"""
Advent of Code 2026 - Day 2: [Puzzle Title]
https://adventofcode.com/2026/day/2
"""

from itertools import pairwise

from src.utils.input_reader import InputReader

COLORS = "roygbv"


class Day02:
    """Solution for Day 2 of Advent of Code 2026."""

    def __init__(self, input_file: str = None):
        """
        Initialize the solution.

        Args:
            input_file: Path to a specific input file
        """
        self.input_reader = InputReader(input_file, year=2026, day=2)
        self.data = self.input_reader.read_text()
        
    @staticmethod
    def _path_length(instructions) -> int:
        """Total steps walking clockwise around the color wheel, starting at 'r'."""
        positions = [0, *map(COLORS.index, instructions)]
        total = 0
        for a, b in pairwise(positions):
            steps = (b - a) % len(COLORS)
            total += steps or len(COLORS)  # same color = full lap
        return total

    def solve_part1(self) -> int:
        """
        Solve part 1: Count path for instruction.

        Returns:
            Solution for part 1
        """
        return self._path_length(self.data)

    def solve_part2(self) -> int:
        """
        Solve part 2: Longest instruction.

        Returns:
            Solution for part 2
        """
        order = "rvbgyo"
        return self._path_length(sorted(self.data, key=order.index))


if __name__ == "__main__":
    day = Day02()
    print(f"Part 1: {day.solve_part1()}")
    print(f"Part 2: {day.solve_part2()}")
