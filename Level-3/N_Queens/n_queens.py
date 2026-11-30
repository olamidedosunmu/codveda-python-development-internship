"""Codveda Level 3 - N-Queens Problem.

This program uses backtracking to place N queens on an N x N chessboard
so that no two queens can attack one another.
"""


# Define a function that checks whether a queen can safely occupy a square.
def is_safe(board: list[list[str]], row: int, column: int, size: int) -> bool:
    # Check the squares above the current square in the same column.
    for previous_row in range(row):
        # Check whether a queen is already in this column.
        if board[previous_row][column] == "Q":
            # Reject this square because two queens cannot share a column.
            return False

    # Start one row above the current square for the upper-left diagonal check.
    row_check = row - 1

    # Start one column to the left for the upper-left diagonal check.
    column_check = column - 1

    # Continue checking while the upper-left diagonal is still on the board.
    while row_check >= 0 and column_check >= 0:
        # Check whether another queen is present on this diagonal square.
        if board[row_check][column_check] == "Q":
            # Reject this square because two queens cannot share a diagonal.
            return False

        # Move one square upward along the diagonal.
        row_check -= 1

        # Move one square left along the diagonal.
        column_check -= 1

    # Reset the row position to the square immediately above the current square.
    row_check = row - 1

    # Start one column to the right for the upper-right diagonal check.
    column_check = column + 1

    # Continue checking while the upper-right diagonal is still on the board.
    while row_check >= 0 and column_check < size:
        # Check whether another queen is present on this diagonal square.
        if board[row_check][column_check] == "Q":
            # Reject this square because two queens cannot share a diagonal.
            return False

        # Move one square upward along the diagonal.
        row_check -= 1

        # Move one square right along the diagonal.
        column_check += 1

    # Return True because the column and both upward diagonals are clear.
    return True


# Define the recursive function that tries to place queens row by row.
def solve_n_queens(board: list[list[str]], row: int, size: int) -> bool:
    # Check whether the current row number equals the board size.
    if row == size:
        # Every row now has a queen, so a complete solution has been found.
        return True

    # Try each column in the current row as a possible queen position.
    for column in range(size):
        # Check whether the current square is safe for a queen.
        if is_safe(board, row, column, size):
            # Place a queen in the safe square.
            board[row][column] = "Q"

            # Recursively try to solve the next row.
            if solve_n_queens(board, row + 1, size):
                # Keep this placement because the remaining rows were solved.
                return True

            # Remove the queen because this placement did not lead to a solution.
            board[row][column] = "."

    # Return False when no column in this row leads to a complete solution.
    return False


# Define a function that creates an empty square chessboard.
def create_board(size: int) -> list[list[str]]:
    # Create a two-dimensional list containing one row of dots for each board row.
    board = [["." for column in range(size)] for row in range(size)]

    # Return the empty board to the part of the program that requested it.
    return board


# Define the main function that obtains the board size and displays the result.
def main() -> None:
    # Display the application title.
    print("===== N-QUEENS SOLVER =====")

    # Begin error handling for the board-size input.
    try:
        # Ask the user for N and convert the response from text to an integer.
        size = int(input("Enter the number of queens (N): "))

    # Handle input that cannot be converted into an integer.
    except ValueError:
        # Explain that the user must enter a whole number.
        print("Please enter a valid whole number.")

        # Stop because the board size is invalid.
        return

    # Check that the board size is a positive integer.
    if size < 1:
        # Tell the user that N must be at least 1.
        print("N must be at least 1.")

        # Stop because a zero-sized or negative board is invalid.
        return

    # Create an empty N x N chessboard.
    board = create_board(size)

    # Start solving from row zero and check whether a valid arrangement exists.
    if solve_n_queens(board, 0, size):
        # Display a heading when a valid arrangement has been found.
        print(f"\nA solution for the {size}-Queens problem:")

        # Visit each row in the completed chessboard.
        for board_row in board:
            # Display Q for a queen and dots for empty squares.
            print(" ".join(board_row))

    # Handle board sizes for which no valid arrangement exists.
    else:
        # Tell the user that no solution was found for the selected board size.
        print(f"No solution exists for N = {size}.")


# Check whether this Python file is being run directly.
if __name__ == "__main__":
    # Start the N-Queens application.
    main()
