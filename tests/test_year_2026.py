"""
Tests for 2026 Advent of Code solutions.
"""

import pytest
from src.year_2026.day_01 import Day01


class TestDay01:
    """Test Day 1 solution."""
    data = """57
    57
    55
    57
    76
    78
    57
    45
    43
    78
    43
    76
    43
    78
    57
    45
    57
    76
    43
    43
    76""".splitlines()

    def test_solve_part1_sample(self):
        """Test part 1 with sample input."""
        # TODO: Add sample input and expected result when puzzle is implemented
        day = Day01(input_file=None)
        day.data = self.data

        # Placeholder test - will need to be updated with actual puzzle
        result = day.solve_part1()
        assert result == 186276

    def test_solve_part2_sample(self):
        """Test part 2 with sample input."""
        # TODO: Add sample input and expected result when puzzle is implemented
        day = Day01(input_file=None)
        day.data = self.data

        # Placeholder test - will need to be updated with actual puzzle
        result = day.solve_part2()
        assert result == 193050


class TestDay02:
    """Test Day 2 solution."""

    def test_solve_part1_sample(self):
        """Test part 1 with sample input."""
        # TODO: Add sample input and expected result when puzzle is implemented
        from src.year_2026.day_02 import Day02

        day = Day02(input_file=None)
        day.data = "obbvb"
        result = day.solve_part1()
        assert result == 16

        day.data = "roygbv"
        result = day.solve_part1()
        assert result == 11

        day.data = "vbgyor"
        result = day.solve_part1()
        assert result == 30

        day.data = "vvvvvv"
        result = day.solve_part1()
        assert result == 35

    def test_solve_part2_sample(self):
        """Test part 2 with sample input."""
        # TODO: Add sample input and expected result when puzzle is implemented
        from src.year_2026.day_02 import Day02

        day = Day02(input_file=None)
        day.data = "rybryb"
        result = day.solve_part2()
        assert result == 32

        day.data = "vrvbvg"
        result = day.solve_part2()
        assert result == 33

        day.data = "groovyyoyo"
        result = day.solve_part2()
        assert result == 55

        day.data = "roygbvroygbvroygbv"
        result = day.solve_part2()
        assert result == 103


class TestDay03:
    """Test Day 3 solution."""
    data = [list(line.strip()) for line in """#######
    #######
    #######
    #######
    #######
    #######
    #######""".splitlines()]

    def test_solve_part1_sample(self):
        """Test part 1 with sample input."""
        # TODO: Add sample input and expected result when puzzle is implemented
        from src.year_2026.day_03 import Day03

        day = Day03(input_file=None)
        day.data = self.data

        result = day.solve_part1()
        # assert result == 30

    def test_solve_part2_sample(self):
        """Test part 2 with sample input."""
        # TODO: Add sample input and expected result when puzzle is implemented
        from src.year_2026.day_03 import Day03

        day = Day03(input_file=None)
        day.data = self.data

        result = day.solve_part2()
        assert result == 196


class TestDay04:
    """Test Day 4 solution."""
    data = """rgbrgbrgbr
    ?rv
    o??v???y
    ??bg?v??
    ??b?????
    ???""".splitlines()

    def test_solve_part1_sample(self):
        """Test part 1 with sample input."""
        # TODO: Add sample input and expected result when puzzle is implemented
        from src.year_2026.day_04 import Day04

        day = Day04(input_file=None)
        day.data = self.data

        result = day.solve_part1()
        assert result == 16

    def test_solve_part2_sample(self):
        """Test part 2 with sample input."""
        # TODO: Add sample input and expected result when puzzle is implemented
        from src.year_2026.day_04 import Day04

        day = Day04(input_file=None)
        day.data = ["rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"]

        # Placeholder test - will need to be updated with actual puzzle
        result = day.solve_part2()
        assert result == 16


class TestDay05:
    """Test Day 5 solution."""
    data = ["[9] [*9] [/2] [1->9] [oct] [bksp]"]

    def test_solve_part1_sample(self):
        """Test part 1 with sample input."""
        from src.year_2026.day_05 import Day05

        day = Day05(input_file=None)
        day.data = self.data

        assert day.solve_part1() == 4268

    def test_solve_part2_sample(self):
        """Test part 2 with sample input."""
        from src.year_2026.day_05 import Day05

        day = Day05(input_file=None)
        day.data = self.data

        assert day.solve_part2() == 35332647


class TestDay06:
    """Test Day 6 solution."""
    data = """7-8
    6-9,8
    1-4,6
    5-7,6,2
    9-2,4
    3-1
    8-3""".splitlines()

    def test_solve_part1_sample(self):
        """Test part 1 with sample input."""
        from src.year_2026.day_06 import Day06

        day = Day06(input_file=None)
        day.data = self.data

        assert day.solve_part1() == 6

    def test_solve_part2_sample(self):
        """Test part 2 with sample input."""
        from src.year_2026.day_06 import Day06

        day = Day06(input_file=None)
        day.data = self.data

        anchors = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        assert day.solve_part2(anchors=anchors, target=7) == "12,22"
