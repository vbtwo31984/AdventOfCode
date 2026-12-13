"""
Advent of Code 2026 - Day 6: Obscured Airfield
https://adventofcode.com/2026/day/6
"""

from collections import defaultdict

from src.utils.input_reader import InputReader


class Day06:
    """Solution for Day 6 of Advent of Code 2026."""

    def __init__(self, input_file: str = None):
        """
        Initialize the solution.

        Args:
            input_file: Path to a specific input file
        """
        self.input_reader = InputReader(input_file, year=2026, day=6)
        self.data = self.input_reader.read_lines()

    def _build_graph(self) -> dict[int, set[int]]:
        """Parse the manual into an undirected adjacency map."""
        graph = defaultdict(set)
        for line in self.data:
            line = line.strip()
            if not line:
                continue
            light, others = line.split("-")
            light = int(light)
            for other in others.split(","):
                other = int(other)
                graph[light].add(other)
                graph[other].add(light)
        return graph

    def _build_grid(self) -> list[list[int]]:
        """Reconstruct the square grid of lights from the wiring."""
        graph = self._build_graph()

        # Corners have exactly 2 connections; start from any of them.
        start = next(light for light, nbrs in graph.items() if len(nbrs) == 2)

        # Walk along one edge: follow non-interior (degree < 4) lights until the next corner.
        first_row = [start]
        placed = {start}
        current = start
        while True:
            nxt = next(
                (n for n in graph[current] if n not in placed and len(graph[n]) < 4),
                None,
            )
            if nxt is None:
                break
            first_row.append(nxt)
            placed.add(nxt)
            current = nxt
            if len(graph[nxt]) == 2:  # reached the next corner
                break

        size = len(first_row)
        grid = [first_row]

        # Each light's only unplaced neighbour is the one directly below it.
        for _ in range(size - 1):
            row = []
            for light in grid[-1]:
                below = next(n for n in graph[light] if n not in placed)
                row.append(below)
                placed.add(below)
            grid.append(row)

        return grid

    def solve_part1(self) -> int:
        """
        Solve part 1: find the ID of the light in the exact middle of the grid.

        Returns:
            Solution for part 1
        """
        grid = self._build_grid()
        mid = len(grid) // 2
        return grid[mid][mid]

    def solve_part2(
        self,
        anchors: dict[int, tuple[int, int]] = None,
        target: int = 2026,
    ) -> str:
        """
        Solve part 2: try all 8 rotations/flips of the grid until lights 1, 2, 3
        sit at their given coordinates (x = row, y = col, plus an offset), then
        report where the target light ends up.

        Returns:
            Solution for part 2, formatted as "x,y"
        """
        if anchors is None:
            anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

        grid = self._build_grid()
        for _ in range(2):
            for _ in range(4):
                where = {light: (r, c) for r, row in enumerate(grid) for c, light in enumerate(row)}
                # Offset that puts light 1 in place; check 2 and 3 agree with it.
                dx = anchors[1][0] - where[1][0]
                dy = anchors[1][1] - where[1][1]
                if all(where[i] == (anchors[i][0] - dx, anchors[i][1] - dy) for i in (2, 3)):
                    r, c = where[target]
                    return f"{r + dx},{c + dy}"
                grid = [list(row) for row in zip(*grid[::-1])]  # rotate 90°
            grid = [row[::-1] for row in grid]  # flip

        raise ValueError("No orientation matches the anchor coordinates")


if __name__ == "__main__":
    day = Day06()
    print(f"Part 1: {day.solve_part1()}")
    print(f"Part 2: {day.solve_part2()}")
