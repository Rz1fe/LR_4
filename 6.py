import random

field = [[' ', ' ', ' '],
         [' ', ' ', ' '],
         [' ', ' ', ' ']]


def show_field():
    print("   0  1  2")
    for i in range(3):
        row = f"{i}  " + "  ".join(field[i])
        print(row)
    print()


def check_win(symbol):
    # все 8 возможных линий
    for i in range(3):
        if field[i][0] == field[i][1] == field[i][2] == symbol:
            return True
        if field[0][i] == field[1][i] == field[2][i] == symbol:
            return True
    if field[0][0] == field[1][1] == field[2][2] == symbol:
        return True
    if field[0][2] == field[1][1] == field[2][0] == symbol:
        return True
    return False


def is_full():
    for row in field:
        if ' ' in row:
            return False
    return True


def make_move(symbol):
    while True:
        move = input(f"Ход игрока {symbol}: ")
        parts = move.replace(",", " ").split()
        if len(parts) != 2:
            print("Введите два числа через запятую, например: 1,1")
            continue
        row, col = parts
        if not (row.isdigit() and col.isdigit()):
            print("Координаты должны быть числами!")
            continue
        row, col = int(row), int(col)
        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("Координаты должны быть от 0 до 2!")
            continue
        if field[row][col] != ' ':
            print("Эта клетка уже занята!")
            continue
        field[row][col] = symbol
        break


def ai_move(symbol, player):
    # ИИ: сначала ищет свой выигрышный ход, потом блокирует игрока
    for sym in (symbol, player):
        for row in range(3):
            for col in range(3):
                if field[row][col] == ' ':
                    field[row][col] = sym
                    won = check_win(sym)
                    field[row][col] = ' '
                    if won:
                        field[row][col] = symbol
                        return
    while True:
        row, col = random.randint(0, 2), random.randint(0, 2)
        if field[row][col] == ' ':
            field[row][col] = symbol
            return


def game(against_computer):
    print("Первым ходит X")
    show_field()
    while True:
        for symbol in ("X", "O"):
            if symbol == "O" and against_computer:
                print("Ход компьютера:")
                ai_move("O", "X")
            else:
                make_move(symbol)
            show_field()
            if check_win(symbol):
                print(f"Победил игрок {symbol}!")
                return
            if is_full():
                print("Ничья!")
                return


def main():
    print("1 - игра для двух игроков")
    print("2 - игра против компьютера")
    mode = input("Выберите режим: ")
    while mode not in ("1", "2"):
        mode = input("Введите 1 или 2: ")
    game(against_computer=(mode == "2"))


main()
