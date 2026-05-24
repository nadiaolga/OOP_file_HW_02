from typing import TypedDict
import pprint


# Создаем специальный тип для словаря ингредиента
class Ingredient(TypedDict):
    ingredient_name: str
    quantity: int
    measure: str

# 2. Шаблон словаря для одного ингредиента в списке покупок
class ShopItem(TypedDict):
    quantity: int
    measure: str

# Структура кулинарной книги: словарь, ключ — название блюда (str), значение — список словарей ингредиентов (list[Ingredient])
# Структура списка покупок: словарь, ключ - название ингридиента (str), значение - словарь
CookBook = dict[str, list[Ingredient]]
ShopList = dict[str, ShopItem]

# Общий класс для кулинарной книги и методов
class CookBookManager:

    def __init__(self, file_path: str) -> None:
        self.my_cook_book: CookBook = self.read_cook_book(file_path)

    def read_cook_book(self, file_path: str) -> CookBook:
        cook_book: CookBook = {}

        with open(file_path, 'r', encoding='utf-8') as book_file:
            while True:
                dish_name = book_file.readline().strip()

                if not dish_name:
                    break

                ingredient_count = int(book_file.readline().strip())
                ingredients_list: list[Ingredient] = []

                for _ in range(ingredient_count):
                    ingredient_line = book_file.readline()
                    parts = [part.strip() for part in ingredient_line.split('|')]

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
                    ingredient_dict: Ingredient = {
                        'ingredient_name': name,
                        'quantity': quantity,
                        'measure': measure
                    }

                    ingredients_list.append(ingredient_dict)

                cook_book[dish_name] = ingredients_list

                # Читаем пустую строку после рецепта
                book_file.readline()

        return cook_book

    # Функция, которая на вход принимает список блюд из cook_book и количество персон, для кого мы будем готовить
    def get_shop_list_by_dishes(self, dishes: list[str], person_count: int) -> ShopList:
        shop_list: ShopList = {}
        for dish in dishes:
            if dish in self.my_cook_book:
                for ingredient in self.my_cook_book[dish]:
                    name = ingredient['ingredient_name']
                    measure = ingredient['measure']
                    total_quantity = ingredient['quantity'] * person_count

                    if name in shop_list:
                        shop_list[name]['quantity'] += total_quantity
                    else:
                        shop_list[name] = {
                            'measure': measure,
                            'quantity': total_quantity
                    }
            else:
                print(f"Блюда '{dish}' нет в кулинарной книге.")

        return shop_list





# Главная функция программы для запуска
def main() :
    # Создаем общий объект, передавая имя файла
    manager = CookBookManager('recipes.txt')

    print("=== Задача 01: Вывод словаря кулинарной книги ===")
    pprint.pprint(manager.my_cook_book, sort_dicts=False, width=100)
    print("\n" + "=" * 50 + "\n")

    print("=== Задача 02: Вывод списка покупок ===")
    shopping_list = manager.get_shop_list_by_dishes(dishes=['Запеченный картофель', 'Омлет'], person_count=2)
    pprint.pprint(shopping_list, sort_dicts=False, width=100)

# Точка входа в программу
if __name__ == '__main__':
    main()