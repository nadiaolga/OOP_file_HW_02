
def merge_files(source_files: list[str], result_file:str) -> None:
    """
    Функция для объединения файлов с сортировкой по количеству строк (Задача 03).
    """

    files_metadata = []

    # Подсчет строк без загрузки текста файлов в память
    for file_name in source_files:
        line_count = 0
        with open(file_name, 'r', encoding='utf-8') as f:
            for _ in f:
                line_count += 1

        # Запоминаем имя файла и сколько в нем строк в виде кортежа
        files_metadata.append((file_name, line_count))

    # Сортировка по количеству строк с помощью lambda
    # x — кортеж (имя, строки), x[1] — это количество строк
    files_metadata.sort(key=lambda x: x[1])

    # Потоковое чтение исходных файлов и запись в итоговый файл
    with open(result_file, 'w', encoding='utf-8') as res_file:
        for file_name, line_count in files_metadata:
            # Записываем имя файла и количество строк
            res_file.write(f"{file_name}\n")
            res_file.write(f"{line_count}\n")

            # Построчно копируем содержимое текущего файла в итоговый
            last_line_ends_with_newline = True
            with open(file_name, 'r', encoding='utf-8') as f:
                for line in f:
                    res_file.write(line)
                    last_line_ends_with_newline = line.endswith('\n')

                # Если в оригинальном файле не было переноса строки в самом конце, дописываем его
            if not last_line_ends_with_newline:
                res_file.write('\n')

    print(f"Файлы успешно объединены в '{result_file}' по возрастанию строк.")

# --- Блок запуска программы для проверки ---
if __name__ == '__main__':
    # Список файлов, которые нужно объединить (важно: создайте их в PyCharm рядом с кодом!)
    files_to_merge = ['1.txt', '2.txt', '3.txt']

    # Имя итогового файла
    output_filename = 'result.txt'

    # Запуск функции
    merge_files(files_to_merge, output_filename)

    # Выводим содержимое итогового файла в консоль для проверки
    print("\n" + "=" * 20 + " СОДЕРЖИМОЕ ИТОГОВОГО ФАЙЛА " + "=" * 20)
    with open(output_filename, 'r', encoding='utf-8') as result_f:
        for line in result_f:
            print(line, end='')  # end='' убирает двойные переносы строк
    print("=" * 68)