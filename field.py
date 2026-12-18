def figure_horse(matrix, row, col):
    #конь
    matrix[row][col] = '♞'
    for step_horse in range(8):
        for step_horse1 in range(8):
            if abs(row - step_horse) * abs(col -step_horse1) == 2:
                matrix[step_horse][step_horse1] = '*'


def figure_rook(matrix, row, col):
    #ладья 
    matrix[row][col] = '♜'
    for step_rook in range(8):
        for step_rook1 in range(8):
            if (step_rook == row or step_rook1 == col) and matrix[step_rook][step_rook1] == '.':
                matrix[step_rook][step_rook1] = '*'


def figure_king(matrix, row, col):
    #король
    matrix[row][col] = '♚'
    for step_king in range(8):
        for step_king1 in range(8):
            diff_col = abs(step_king - row)
            diff_row = abs(step_king1 - col)
            if (diff_col <= 1 and diff_row <= 1) and (diff_row + diff_col != 0):
                matrix[step_king][step_king1] = '*'


def figure_bishop(matrix, row, col):
    #слон
    matrix[row][col] = '♝'
    for step_bishop in range(8):
        for step_bishop1 in range(8):
            diff_col = abs(step_bishop - row)
            diff_row = abs(step_bishop1 - col)
            if abs(step_bishop - row) == abs(step_bishop1 - col) and (diff_row + diff_col != 0):
                matrix[step_bishop][step_bishop1] = '*'


def figure_queen(matrix, row, col):
    #ферзь
    matrix[row][col] = '♛'
    for step_queen in range(8):
        for step_queen1 in range(8):
            diff_col = abs(step_queen - row)
            diff_row = abs(step_queen1 - col)
            if ((abs(step_queen - row) == abs(step_queen1 - col)) or (step_queen == row or step_queen1 == col)) and (diff_row + diff_col != 0):
                matrix[step_queen][step_queen1] = '*'


def figure_pawn(matrix, row, col):
    #пешка
    matrix[row][col] = '♟'
    if row - 1 >= 0:
        matrix[row - 1][col] = '*'
    if row == 6:
        matrix[row - 2][col] = '*'


#создаём общую матрицу 
matrix = []
for i in range(8):
    s = ['.'] * 8
    matrix.append(s)


def find_figure(matrix, figure):
    for i in range(8):
        for j in range(8):
            if matrix[i][j] == figure:
                return i, j
    return None
def clear_marks(matrix):
    for i in range(8):
        for j in range(8):
            if matrix[i][j] == '*':
                matrix[i][j] = '.'


def field(step, figure):
    clear_marks(matrix)
    col = (ord(step[0]) - ord('a'))
    row = 8 - int(step[1])
    old_pos = find_figure(matrix, figure)
    if old_pos:
        old_row, old_col = old_pos
        matrix[old_row][old_col] = '.'
    matrix[row][col] = figure
    if figure in all_figure:
        all_figure[figure](matrix, row, col)
    else:
        print(f'Неизвестная фигура: {figure}')
        return False
    
    print('  a b c d e f g h')
    for i in range(8):
        print(8 - i, end = ' ')
        for j in range(8):
            print(matrix[i][j], end = ' ')
        print()
    return True


def setup_pieces(matrix):
    
    matrix[7] = ['♜', '♞', '♝', '♛', '♚', '♝', '♞', '♜'] 
    matrix[6] = ['♟'] * 8


    matrix[0] = ['♖', '♘', '♗', '♕', '♔', '♗', '♘', '♖'] 
    matrix[1] = ['♙'] * 8


setup_pieces(matrix)
def board():
    print('  a b c d e f g h')
    for i in range(8):
        print(8 - i, end = ' ')
        for j in range(8):
            print(matrix[i][j], end = ' ')
        print()
        
def check_step(step):
    if len(step) != 2:
        return False
    step_1 = step[0]
    step_2 = step[1]
    if step_1 not in col_name or step_2 not in row_name:
        return False
    return True
col_name = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
row_name = ['1', '2', '3', '4', '5', '6', '7', '8']    
all_figure = {'♚': figure_king,
              '♛': figure_queen,
              '♜': figure_rook,
              '♝': figure_bishop,
              '♞': figure_horse,
              '♟': figure_pawn
              }
board()
while True:
    step = input('Введите ход фигуры(Используйте формат: буква (a-h) + цифра (1-8). Пример: d4):')
    if check_step(step):
        break
    print('Некорректная клетка. Используйте формат: буква (a-h) + цифра (1-8). Пример: d4')
while True:
    figure = input('Выведите одну из фигур(♚,♛,♜,♝,♞,♟):')
    if figure in all_figure:
        break
    print('Такой фигуры нет, выбери из списка')
field(step, figure)
