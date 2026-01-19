

labirint=input("Введите лабиринт(25 символов): ")
print('Лабиринт:')
for i in range(0,25,5):
    print(labirint[i:i+5])
    #
index_start = labirint.index('н')
row_start = index_start//5
col_start = index_start%5
print (f'Выход находится: сторка {row_start} столбец {col_start}')
#
index_finish = labirint.index('ф')
row_finish = index_finish//5
col_finish = index_finish%5
print (f'Выход находится: сторка {row_finish} столбец {col_finish}')
#
distance = abs(row_start - row_finish) + abs(col_start - col_finish)
print (f'Растояние между выходом и входом: {distance}')
#
coins = labirint.count('м')
print(f'Монеты:🟡x{coins}')
#
traps = labirint.count('л')
enemies = labirint.count('з')

lost_hp = traps * 10 + enemies * 50
remaining_hp = 100 - lost_hp

hearts = remaining_hp // 10
lost_hearts = lost_hp // 10

print('Здоровье игрока: ')
print(f'{'♥' * hearts}{'♡' * lost_hearts}')
#
emoji_map = {
    '0':'⬜',
    '1':'⬛',
    'л':'🔷',
    'м': '🟡',
    'ф':'🟫',
    'з':'🐷',
    'н':'⭐'
}
print('Лабиринт с эмодзи: ')
for i in range(0,25,5):
    row =''
    for symbol in labirint[i:i+5]:
        row += emoji_map[symbol]
    print(row)


#н010м110010л0м0001з000мф1