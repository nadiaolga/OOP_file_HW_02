def read_cook_book(file_path):
    cook_book = {}

    with open(file_path, 'r', encoding='utf-8') as book_file:
        while True:
            dish_name = book_file.readline().strip()

            if not dish_name:
                break

            ingredient_count = int(book_file.readline().strip())
            ingredients_list = []

            for _ in range(ingredient_count):
                ingredient_line = book_file.readline().strip()
                parts = ingredient_line.split(' | ')

                # 1. Забираем имя (если строка пустая, пишем "Неизвестно")
                name = parts[0] if len(parts) > 0 else "Неизвестный ингредиент"

                # 2. Проверяем наличие и правильность количества
                if len(parts) > 1 and parts[1].isdigit():
                    quantity = int(parts[1])
                else:
                    quantity = 0  # значение по умолчанию, если количества нет или это буквы

                # 3. Проверяем наличие единицы измерения
                if len(parts) > 2:
                    measure = parts[2]
                else:
                    measure = "по вкусу"  # значение по умолчанию

                # 4. Собираем базовый словарь
                ingredient_dict = {
                    'ingredient_name': name,
                    'quantity': quantity,
                    'measure': measure
                }

                # 5. Если параметров больше 3, сохраняем их как примечание!
                # if len(lines_extra := parts[3:]):
                #     ingredient_dict['notes'] = ", ".join(lines_extra)

                # 5. Дополнительные параметры (если будут в файле)
                # lines_extra = parts[3:]
                #
                # if len(lines_extra):
                #     ingredient_dict['notes'] = ", ".join(lines_extra)

                # for _ in range(ingredient_count):
                #     ingredient_line = book_file.readline().strip()
                #     name, quantity, measure = ingredient_line.split(' | ')
                #
                #     ingredients_list.append({
                #         'ingredient_name': name,
                #         'quantity': int(quantity),
                #         'measure': measure
                #     })

                ingredients_list.append(ingredient_dict)

            cook_book[dish_name] = ingredients_list

            # Читаем пустую строку после рецепта
            book_file.readline()

    return cook_book

# Главная функция программы для запуска
def main():
    # Передаем имя файла. Если он лежит в той же папке, достаточно просто 'recipes.txt'
    my_cook_book = read_cook_book('recipes.txt')

    # Красиво выведем результат в консоль
    import pprint
    pprint.pprint(my_cook_book, sort_dicts=False, width=100)


# Точка входа в программу
if __name__ == '__main__':
    main()