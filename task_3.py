# Пуста послідовність
items = []
one = input("Введіть 1 число послідовності: ")

lastItem = int(one) # Фіксую останій елемент послідовності
items.append(lastItem) #Додали 1 число

#Якщо пустий рядок, тоді виходимо із циклу
while one!='':
    one = input("Вкажіть наступне число: ")
    if one == '': # Якщо пустий рядок перериваємо виконання
        break
    nextItem = int(one) # Отримуємо ціле значення із наступного числа
    if lastItem < nextItem: # Якщо послідвність зростає
        items.append(nextItem) # додаємо елемент у послідовність
        lastItem = nextItem # попередній елемент стає останім

print("Items", items)
