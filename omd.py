import random
import time


def step1():
    print(
        'Утка-маляр 🦆 решила выпить зайти в бар. '
        'Взять ей зонтик? ☂️'
    )
    option = ''
    options = {'да': True, 'нет': False}
    while option not in options:
        print('Выберите: {}/{}'.format(*options))
        option = input()

    if options[option]:
        return step2_umbrella()
    return step2_no_umbrella()

def step2_umbrella():
    print('*Утка-маляр шагает в сторону бара*')
    time.sleep(1)
    print(
        'Начинается ливень!\n'
        'С зонтом он не страшен! ☂️'
    )
    time.sleep(1)
    print('Утка дошла до бара, но пройдёт ли она фейс-контроль? Зависит от настроения охраны...')
    time.sleep(3)
    if random.randint(0, 1):
        print('Ура! Утка смогла попасть в бар в свой единственный выходной!')
    else:
        print('Эх, как всегда')

def step2_no_umbrella():
    print('*Утка-маляр шагает в сторону бара*')
    time.sleep(1)
    print(
        'Начинается ливень!\n'
        'Курица предлагает угадать число до 9 за 4 вопроса взамен на зонтик'
        'Согласиться на игру? ☂️'
    )
    option = ''
    options = {'да': True, 'нет': False}
    while option not in options:
        print('Выберите: {}/{}'.format(*options))
        option = input()

    if options[option]:
        n = random.randint(0, 9)
        for i in range(4):
            print('Как думаешь, какое число загадала курица?')
            a = input()
            if a.isdigit() and len(a) == 1:
                num = int(a)
                if num == n:
                    print('Ура, утка-маляр выиграла зонт!☂')
                    return
                elif num < n:
                    print('Загаданное число больше.')
                else:
                    print('Загаданное число меньше.')
        print('Всё, утка проиграла и осталась мокнуть под дождём в раздумьях что же всё-таки за число такое...')
    else:
        print('А просто летний дождь прошёл,\nНормальный летний дождь.')


if __name__ == '__main__':
    step1()
