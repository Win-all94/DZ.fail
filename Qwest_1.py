cook_book = {}

with open('recipes.txt', encoding='utf-8') as file:
    lines = iter(file)  # Создаем итератор для последовательной обработки каждой строки

    for line in lines:
        # Получаем название блюда (первая непустая строка блока)
        dish_name = line.strip()

        if not dish_name:
            continue  # Если встретили пустую строку — пропускаем её

        # Считываем количество ингредиентов
        num_ingredients = int(next(lines))

        ingredients_list = []

        for _ in range(num_ingredients):
            # Читаем следующую строку с ингредиентом
            ingredient_line = next(lines).strip()
            parts = ingredient_line.split('|')
            ingredient_dict = {
                'ingredient_name': parts[0].strip(),
                'quantity': int(parts[1].strip()),
                'measure': parts[2].strip()
            }
            ingredients_list.append(ingredient_dict)

        # Добавляем рецепт в книгу рецептов
        cook_book[dish_name] = ingredients_list