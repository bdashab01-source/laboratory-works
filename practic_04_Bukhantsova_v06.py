# Практическое занятие №4. Файлы и исключения
# ИНБ-б-о-26-1. Буханцова Дарья Алексеевна
# Вариант: 6


#* Задача 1 (базовый уровень)
# Запишите в файл список из 10 целых чисел с помощью writelines(). Не забудьте
# про переводы строк. Прочитайте файл и выведите только четные числа.

def write_and_filter_evens(filename: str, numbers: list[int]) -> list[int]:
    """Записывает числа через writelines() и возвращает список четных чисел из файла."""
    with open(filename, "w", encoding="utf-8") as f:
        f.writelines(f"{num}\n" for num in numbers)

    evens: list[int] = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            token = line.strip()
            if token:
                value = int(token)
                if value % 2 == 0:
                    evens.append(value)
    return evens


#? Задача 2 (средний уровень)
# Напишите функцию, читающую числа из файла и возвращающую сразу сумму,
# минимум, максимум и количество (одним return). Распакуйте результат в четыре
# переменные при вызове.

def file_number_stats(filename: str) -> tuple[float, float, float, int]:
    """Читает числа из файла и возвращает (сумма, минимум, максимум, количество)."""
    total = 0.0
    count = 0
    min_val: float | None = None
    max_val: float | None = None

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            token = line.strip()
            if not token:
                continue
            num = float(token)
            total += num
            count += 1
            if min_val is None or num < min_val:
                min_val = num
            if max_val is None or num > max_val:
                max_val = num

    if count == 0 or min_val is None or max_val is None:
        raise ValueError("В файле не найдено ни одного числа.")

    return total, min_val, max_val, count


#! Задача 3 (продвинутый уровень)
# Напишите функцию, устойчиво читающую числа из файла с «мусором» (пропуски,
# запятая вместо точки, пробелы): приводит корректные значения к float,
# некорректные - в лог. Сравните суммарную статистику с ручным расчетом.

def read_dirty_floats(src_path: str, log_path: str) -> list[float]:
    """Устойчиво читает вещественные числа из 'грязного' файла, ошибки пишет в лог."""
    values: list[float] = []

    with open(src_path, "r", encoding="utf-8") as src, open(log_path, "w", encoding="utf-8") as log:
        for line_num, raw_line in enumerate(src, start=1):
            cleaned = raw_line.strip()
            if not cleaned:
                log.write(f"Строка {line_num}: пустая строка пропущена\n")
                continue

            # Убираем внутренние пробелы (разделители разрядов) и заменяем запятую на точку
            normalized = cleaned.replace(" ", "").replace(",", ".")
            try:
                val = float(normalized)
            except ValueError:
                log.write(f"Строка {line_num}: некорректное значение {cleaned!r}\n")
                continue

            values.append(val)

    return values


if __name__ == "__main__":
    print("=== Задача 1 (базовый уровень) ===")
    ten_nums = [3, 12, 7, 18, 25, 40, 11, 6, 9, 22]
    nums_file = "pz4_v6_numbers.txt"
    even_nums = write_and_filter_evens(nums_file, ten_nums)
    print("Записанные 10 чисел:", ten_nums)
    print("Четные числа из файла:", even_nums)

    print("\n=== Задача 2 (средний уровень) ===")
    total_s, min_v, max_v, cnt = file_number_stats(nums_file)
    print(f"Распаковано: сумма={total_s:.2f}, мин={min_v:.2f}, макс={max_v:.2f}, кол-во={cnt}")

    print("\n=== Задача 3 (продвинутый уровень) ===")
    dirty_file = "pz4_v6_dirty.txt"
    error_log = "pz4_v6_errors.log"
    with open(dirty_file, "w", encoding="utf-8") as f:
        f.write(
            "  12,5  \n"
            "\n"
            "1 000,25\n"
            "abc\n"
            "-4.75\n"
            "  32,0\n"
            "12..3\n"
            "10.0\n"
        )
    parsed_vals = read_dirty_floats(dirty_file, error_log)
    # Ручной контрольный расчет: 12.5 + 1000.25 + (-4.75) + 32.0 + 10.0 = 1050.0, среднее = 210.0
    expected_sum = 1050.0
    expected_avg = 210.0
    actual_sum = sum(parsed_vals)
    actual_avg = actual_sum / len(parsed_vals)

    print("Распознанные числа:", parsed_vals)
    print(f"Сумма: получено {actual_sum:.2f}, ручной расчет {expected_sum:.2f}, совпало: {abs(actual_sum - expected_sum) < 1e-9}")
    print(f"Среднее: получено {actual_avg:.2f}, ручной расчет {expected_avg:.2f}, совпало: {abs(actual_avg - expected_avg) < 1e-9}")
    print("Журнал ошибок (pz4_v6_errors.log):")
    with open(error_log, "r", encoding="utf-8") as f:
        print(f.read().strip())


# Контрольные вопросы

# 1. Режимы открытия файла:
#    - `'r'`: только чтение (при отсутствии файла возникает `FileNotFoundError`).
#    - `'w'`: запись с созданием файла или полной перезаписью существующего.
#    - `'a'`: дозапись в конец файла (создает файл при отсутствии, старое содержимое сохраняется).

# 2. Конструкция `with open(...) as f:` использует менеджер контекста: файл
#    автоматически закрывается и сбрасывает буферы при выходе из блока, даже
#    если внутри возникло исключение.

# 3. Открытие существующего файла в режиме `'w'` сразу очищает его содержимое,
#    оставляя только вновь записанные данные. Для сохранения прежних строк
#    нужно открывать файл в режиме дозаписи `'a'`.

# 4. Метод `write()` записывает строго переданные символы, позволяя собирать
#    одну строку частями. Для записи нескольких строк `'\n'` добавляют явно.

# 5. `read()` читает весь файл целиком; `readline()` читает одну строку;
#    `readlines()` загружает все строки в список. Для большого файла
#    предпочтительна построчная итерация `for line in f:`.

# 6. В файле строки разделены символом `'\n'`, который сохраняется при чтении.
#    При сравнении и печати его удаляют через `.strip()` или `.rstrip("\r\n")`.

# 7. Построчная итерация `for line in f:` держит в памяти одну текущую строку
#    (расход памяти O(1) относительно числа строк), тогда как `readlines()`
#    сразу загружает весь файл целиком (O(N)).

# 8. Переменные-накопители (`total = 0.0`, `count = 0`) инициализируются до
#    цикла обхода файла и обновляются внутри цикла на каждой корректной строке.

# 9. Исключение - ошибка времени выполнения программы. Если оно не перехвачено
#    блоком `try/except`, интерпретатор аварийно останавливает программу и
#    выводит трассировку стека (traceback).

# 10. `try` содержит защищаемый код; `except` обрабатывает указанные исключения;
#     `else` выполняется при отсутствии ошибок; `finally` выполняется всегда.
#     `finally` обязателен для гарантированного освобождения ресурсов (файл,
#     сетевое соединение, блокировка).

# 11. Голый `except:` перехватывает вообще все исключения, включая системные
#     (`KeyboardInterrupt`, `SystemExit`) и ошибки в коде (`NameError`, `TypeError`),
#     скрывая реальные дефекты программы.

# 12. Перехват `FileNotFoundError`:
#       try:
#           with open(path, encoding="utf-8") as f:
#               data = f.read()
#       except FileNotFoundError:
#           print(f"Файл '{path}' не найден. Проверьте имя и расположение файла.")
#     Полезное сообщение содержит имя проблемного файла и понятную рекомендацию.

# 13. Цикл вычислений с файлами: чтение -> очистка и обработка -> запись отчета.
#     Уместно выделять функции `read_data`, `process_data`, `write_report` и `main()`.

# 14. Ошибка в одной строке не должна срывать обработку остальных данных: разбор
#     строки оборачивают в `try/except ValueError`, пропуская битую строку и
#     фиксируя ее номер и текст в отдельном файле-логе.

# 15. Правильность проверяют на контрольном файле с известным ручным расчетом
#     (включая пустые и битые строки). Результат записывают в новый файл, чтобы
#     при сбое не повредить исходные данные.
