"""Codveda Level 3 - N-Queens Problem.

This program uses backtracking to find one arrangement of N queens on an
N x N chessboard so that no two queens attack one another.
"""


def is_safe(board: list[list[str]], row: int, column: int, size: int) -> bool:  # Define a function that checks whether a queen can be placed safely.
    for previous_row in range(row):  # Check every row above the current row in the selected column.
        if board[previous_row][column] == "Q":  # Check whether another queen already occupies this column.
            return False  # Reject this position because two queens cannot share a column.

    row_check = row - 1  # Start checking the upper-left diagonal one row above the current position.
    column_check = column - 1  # Start checking the upper-left diagonal one column to the left.
    while row_check >= 0 and column_check >= 0:  # Continue while the upper-left diagonal remains on the board.
        if board[row_check][column_check] == "Q":  # Check whether a queen is present on this diagonal.
            return False  # Reject this position because queens cannot share a diagonal.
        row_check -= 1  # Move one row farther upward on the diagonal.
        column_check -= 1  # Move one column farther left on the diagonal.

    row_check = row - 1  # Start checking the upper-right diagonal one row above the current position.
    column_check = column + 1  # Start checking the upper-right diagonal one column to the right.
    while row_check >= 0 and column_check < size:  # Continue while the upper-right diagonal remains on the board.
        if board[row_check][column_check] == "Q":  # Check whether a queen is present on this diagonal.
            return False  # Reject this position because queens cannot share a diagonal.
        row_check -= 1  # Move one row farther upward on the diagonal.
        column_check += 1  # Move one column farther right on the diagonal.

    return True  # The column and both upper diagonals are clear, so this position is safe.


def solve_n_queens(board: list[list[str]], row: int, size: int) -> bool:  # Define the recursive backtracking function.
    if row == size:  # Check whether all rows have received a queen.
        return True  # Return success because a complete valid arrangement has been found.

    for column in range(size):  # Try every column in the current row.
        if is_safe(board, row, column, size):  # Check whether the current square is safe for a queen.
            board[row][column] = "Q"  # Place a queen in the safe square.

            if solve_n_queens(board, row + 1, size):  # Recursively try to place a queen in the next row.
                return True  # Keep this arrangement if all later rows can be solved.

            board[row][column] = "."  # Backtrack by removing the queen when this choice leads to a dead end.

    return False  # Report failure when no column in this row leads to a complete solution.


def create_board(size: int) -> list[list[str]]:  # Define a function that creates an empty square chessboard.
    board = [["." for column in range(size)] for row in range(size)]  # Build a 2D list filled with empty-square symbols.
    return board  # Return the newly created chessboard.


def main() -> None:  # Define the main function that obtains the board size and displays a solution.
    print("===== N-QUEENS SOLVER =====")  # Display the program title.

    try:  # Start error handling for the user's board-size input.
        size = int(input("Enter the number of queens (N): "))  # Ask for N and convert the response into an integer.
    except ValueError:  # Handle input that is not a whole number.
        print("Please enter a valid whole number.")  # Explain the required input format.
        return  # Stop because the board size is not valid.

    if size < 1:  # Check that the board size is a positive integer.
        print("N must be at least 1.")  # Tell the user that the board must contain at least one square.
        return  # Stop because a zero-sized or negative board is invalid.

    board = create_board(size)  # Create an empty N x N chessboard represented as a 2D list.

    if solve_n_queens(board, 0, size):  # Start placing queens from row zero and check whether a solution exists.
        print(f"\nA solution for the {size}-Queens problem:")  # Announce that a valid arrangement was found.
        for board_row in board:  # Visit each row of the solved chessboard.
            print(" ".join(board_row))  # Display the row as space-separated squares.
    else:  # Handle board sizes for which no arrangement is possible.
        print(f"No solution exists for N = {size}.")  # Inform the user that no valid placement was found.


if __name__ == "__main__":  # Check whether this file is being executed directly.
    main()  # Run the N-Queens application.
