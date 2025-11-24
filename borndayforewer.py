year_ap = int(input('Введите год рождения Пушкина: '))
while year_ap != 1799:
    print('Неверно, попробуйте еще раз: ')
    year_ap = int(input('Введите год рождения Пушкина: '))

if year_ap == 1799:
    print('Верно!', 'А дата?')
    date = int(input('Введите дату: '))

while date != 6:
    print('Неверно')
    date = int(input('Введите дату: '))

if date == 6:
    print('Все верно!')