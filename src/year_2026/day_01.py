"""
Advent of Code 2026 - Day 1: [Puzzle Title]
https://adventofcode.com/2026/day/1
"""

from collections import Counter

from src.utils.input_reader import InputReader


class Day01:
    """Solution for Day 1 of Advent of Code 2026."""

    def __init__(self, input_file: str = None):
        """
        Initialize the solution.

        Args:
            input_file: Path to a specific input file
        """
        self.input_reader = InputReader(input_file, year=2026, day=1)
        self.data = self.input_reader.read_lines()


    def solve_part1(self) -> int:
        """
        Solve part 1: [Description of part 1].

        Returns:
            Solution for part 1
        """
        counts = Counter(int(line) for line in self.data if line.strip())
        result = 1
        for number, _ in counts.most_common(3):
            result *= number
        return result

    def solve_part2(self) -> int:
        """
        Solve part 2: [Description of part 2].

        Returns:
            Solution for part 2
        """
        counts = Counter(int(line) for line in self.data if line.strip())
        result = 1
        for number, _ in counts.most_common()[-3:]:
            result *= number
        return result


if __name__ == "__main__":
    day = Day01()
    print(f"Part 1: {day.solve_part1()}")
    print(f"Part 2: {day.solve_part2()}")
