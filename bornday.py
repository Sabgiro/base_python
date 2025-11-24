year_ap = int(input('Введите год рождения Александра пушкина: '))
#date = 6
if year_ap == 1799:
    print('Правильно!', 'а в какой день?')
    date = int(input('Введите дату: '))
    if date == 6:
        print('Все верно!')
    elif date != 6:
        print('Неправильно')
elif year_ap != 1799:
    print('Неправильно')