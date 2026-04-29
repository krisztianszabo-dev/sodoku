sudoku= [
    [0,0,6,0,0,4],
    [0,2,0,6,0,0],
    [0,4,0,0,0,5],
    [2,0,0,0,6,0],
    [0,0,4,0,5,0],
    [5,0,0,3,0,0]
]

def valid(matrix, row, column, number):
    #Check row
    for i in range(len(matrix)):
        if matrix[row][i] == number:
            return False
    #Check column
    for i in range(len(matrix)):
        if matrix[i][column] == number:
            return False

    #Check diagonal
    if row == column:
        for i in range(len(matrix)):
            if matrix[i][i] == number:
                return False

    if row + column == len(matrix) - 1:
        for i in range(len(matrix)):
            if matrix[i][len(matrix) - 1 - i] == number:
                return False

    return True


def solve(matrix):

    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == 0:
                for number in range(1, 7):
                    if valid(matrix, i, j, number):
                        matrix[i][j] = number
                        if solve(matrix):
                            return True
                        matrix[i][j] = 0
                return False
    return True


def matrixprint(matrix):
  for row in matrix:
    print("".join(map(str,row)))



print("Solve this Sudoku:")
print(matrixprint(sudoku))

if solve(sudoku):
  print("The solution:")
  matrixprint(sudoku)
else:
  print("No solution:")