#Elon Musk - 1971
#Bill Gates - 1955
#Trump - 1946
#Ronaldo - 1985
#Lionel Messi -1987
while True:
    elon = int(input('Год рождения Илона Маска: '))
    bill = int(input('Год рождения Билл Гейтса: '))
    trump = int(input('Год рождения Трампа: '))
    ronaldo = int(input('Год рождения Роналдо: '))
    messi = int(input('Год рождения Месси: '))

    true_answers = 0
    false_answers = 0

    if elon == 1971:
        true_answers += 1
    elif elon != 1971:
        false_answers +=1

    if bill == 1955:
        true_answers += 1
    elif bill != 1955:
        false_answers += 1

    if trump == 1946:
        true_answers += 1
    elif trump != 1946:
        false_answers += 1

    if ronaldo == 1985:
        true_answers += 1
    elif ronaldo != 1985:
        false_answers += 1

    if messi == 1987:
        true_answers += 1
    elif messi != 1987:
        false_answers += 1

    print(f'Количество правильных ответов: {true_answers}')
    print(f'Количество неверных ответов: {false_answers}')

    true_ans = true_answers * 100 // 5
    false_ans = false_answers * 100 // 5

    print(f'Процент верных ответов: {true_ans}')
    print(f' процент неверных ответов: {false_ans}')

    answer = input('Хотите начать сначала? да/нет ')
    if answer != 'да':
        break


