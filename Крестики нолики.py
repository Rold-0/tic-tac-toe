area = list(range(1,10))  # список для ходов

def show_area(area): # визуальное поле для игры
    print("-"*7)
    for i in range(3):
        print(f'|{area[0+i*3]}|{area[1+i*3]}|{area[2+i*3]}|')
        print("-"*7)
show_area(area) # поле показано в начале

def player_move(x_or_o): # ввод пользователем координат для хода
    active=False
    while not active:
        player_input = input("Поставить ход на позицию:")
        try:                                # проверка на правильный тип данных, здесь на integer
            player_input = int(player_input)
        except ValueError:
            print("Вы должны ввести цифру!")
            continue
        if player_input in range(1,10):              # проверка на ввод числа от 1 до 9
            if str(area[player_input-1]) not in "xo": # занята ли клетка
                area[player_input-1] = x_or_o
                active=True
            else:
                print("Эта клетка уже занята!")
        else:
            print("Введите число от 1 до 9.")

def victory(area): # функция проверяет состояние победы в игре
    victory_condition = ((0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6))
    for j in victory_condition:
        if area[j[0]] == area[j[1]] == area[j[2]]: # все идущие друг за другом клетки имеют один символ
            return area[j[0]]
    return False

def game(area): # основной скелет игры
    moves = 0 # счетчик ходов
    end = False # проверка завершенности игры
    while not end:
        show_area(area)
        if moves % 2 == 0:  # передача права хода от одного игрока к другому
            player_move("x")
        else:
            player_move("o")
        moves += 1
        win = victory(area) # 3 в ряд = победа
        if win:
            print("ПОБЕДА")
            end = False
            break
        if moves == 9:    # все клетки заполнены = ничья
            print("НИЧЬЯ")
            break
    show_area(area) # показывает поле после каждого хода
game(area) # запуск игры




