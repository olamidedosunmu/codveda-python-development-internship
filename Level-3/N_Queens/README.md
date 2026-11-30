# N-Queens Problem

**Codveda Technologies — Python Development Internship**  
**Level 3 project**

## Overview

This command-line program solves the N-Queens problem. It places N queens on an N x N chessboard so that no two queens share a column or diagonal. The program places exactly one queen in each row, which also guarantees that no two queens share a row.

## Features

- Represents the chessboard as a two-dimensional Python list.
- Uses recursive backtracking to try safe queen positions.
- Checks the column and both upward diagonals before placing a queen.
- Removes a queen and tries another position when a choice leads to a dead end.
- Validates that N is a positive integer.
- Reports when no solution exists (for example, N = 2 or N = 3).
- Displays one valid solution when one is found.

## Requirements

- Python 3
- No third-party packages are required.

## How to run

1. Open a terminal in this folder.
2. Run:

   ```bash
   python n_queens.py
   ```

3. Enter a board size, such as `4` or `8`.

A `Q` represents a queen and a `.` represents an empty square. The program finds and displays one valid solution, not every possible solution.

## Test examples

- `N = 1`: one queen can be placed on the only square.
- `N = 2` and `N = 3`: no solution exists.
- `N = 4`: a valid arrangement exists.
