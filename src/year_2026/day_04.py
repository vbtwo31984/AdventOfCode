"""
Advent of Code 2026 - Day 4: Perilous Pier
https://adventofcode.com/2026/day/4
"""

from src.utils.input_reader import InputReader


class Day04:
    """Solution for Day 4 of Advent of Code 2026."""

    def __init__(self, input_file: str = None):
        """
        Initialize the solution.

        Args:
            input_file: Path to a specific input file
        """
        self.input_reader = InputReader(input_file, year=2026, day=4)
        self.data = self.input_reader.read_lines()

    @staticmethod
    def _num_instructions(code: str) -> int:
        """
        Shortest instruction cycle that can print the barcode.

        With k instructions, position i is printed by instruction i % k, so
        k works when every residue class code[r::k] has at most one known color.
        """
        return next(
            (k for k in range(1, len(code) + 1)
             if all(len(set(code[r::k]) - {'?'}) <= 1 for r in range(k))),
            len(code),
        )

    def solve_part1(self) -> int:
        """
        Solve part 1: sum of minimum instruction counts over all barcodes.

        Returns:
            Solution for part 1
        """
        return sum(self._num_instructions(line.strip()) for line in self.data)

    def solve_part2(self) -> int:
        """
        Solve part 2: minimum instruction count for all lines joined into one barcode.

        Returns:
            Solution for part 2
        """
        return self._num_instructions("".join(line.strip() for line in self.data))


if __name__ == "__main__":
    day = Day04()
    print(f"Part 1: {day.solve_part1()}")
    print(f"Part 2: {day.solve_part2()}")
