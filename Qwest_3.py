def count_lines(filename):
    """Подсчет количества строк в файле"""
    with open(filename, mode="r", encoding="utf-8") as f:
        lines = len(f.readlines())
    return lines

filenames = ["1.txt", "2.txt", "3.txt"]  # Это тестовый набор файлов, подставьте ваши реальные файлы

# Подсчет количества строк в каждом файле
files_with_counts = [(filename, count_lines(filename)) for filename in filenames]

# Сортируем файлы по количеству строк (меньше → больше)
sorted_files = sorted(files_with_counts, key=lambda x: x[1])

# Создание результата в выходном файле
output_filename = "result.txt"
with open(output_filename, mode="w", encoding="utf-8") as result_file:
    for filename, line_count in sorted_files:
        # Пишем имя файла и количество строк
        result_file.write(f"{filename}\n")
        result_file.write(f"{line_count}\n")

        # Пишем содержимое файла
        with open(filename, mode="r", encoding="utf-8") as current_file:
            content = current_file.read()
            result_file.write(content)