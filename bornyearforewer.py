year_ap = int(input('Введите год рождения Пушкина: '))

while year_ap != 1799:
    print('Неправильно, попробуйте еще раз: ')
    year_ap = int(input('Введите год рождения пушкина: '))

    if year_ap == 1799:
        print('Верно!')