"""
Advent of Code 2026 - Day 3: [Puzzle Title]
https://adventofcode.com/2026/day/3
"""

from itertools import permutations

from src.utils.input_reader import InputReader


class Day03:
    """Solution for Day 3 of Advent of Code 2026."""

    def __init__(self, input_file: str = None):
        """
        Initialize the solution.

        Args:
            input_file: Path to a specific input file
        """
        self.input_reader = InputReader(input_file, year=2026, day=3)
        self.data = self.input_reader.read_grid()

    def _count_squares(self, rotated: bool) -> int:
        """Count squares whose four corners are all '#'."""
        points = {(r, c) for r, row in enumerate(self.data)
                         for c, ch in enumerate(row) if ch == '#'}
        total = 0
        for (r1, c1), (r2, c2) in permutations(points, 2):
            dr, dc = r2 - r1, c2 - c1

            # count each square once: only sides pointing down / down-right
            if dr <= 0 or dc < 0:
                continue
            # part 1 only wants axis-aligned squares
            if dc != 0 and not rotated:
                continue

            # rotate the side (dr, dc) by 90° to get the other two corners
            corner3 = (r1 - dc, c1 + dr)
            corner4 = (r2 - dc, c2 + dr)
            if corner3 in points and corner4 in points:
                total += 1
        return total

    def solve_part1(self) -> int:
        """
        Solve part 1: count axis-aligned squares.

        Returns:
            Solution for part 1
        """
        return self._count_squares(rotated=False)

    def solve_part2(self) -> int:
        """
        Solve part 2: count squares of any rotation.

        Returns:
            Solution for part 2
        """
        return self._count_squares(rotated=True)


if __name__ == "__main__":
    day = Day03()
    print(f"Part 1: {day.solve_part1()}")
    print(f"Part 2: {day.solve_part2()}")
