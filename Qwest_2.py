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

        
def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}  # Словарь для хранения списка покупок

    for dish in dishes:
        # Получаем список ингредиентов текущего блюда
        ingredients = cook_book.get(dish, [])

        for ingredient in ingredients:
            ingredient_name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity_per_serving = ingredient['quantity'] * person_count

            # Добавляем или обновляем количество ингредиента в списке покупок
            if ingredient_name in shop_list:
                shop_list[ingredient_name]['quantity'] += quantity_per_serving
            else:
                shop_list[ingredient_name] = {'measure': measure, 'quantity': quantity_per_serving}

    return shop_list

# Проверяем работу функции
shop_list = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)
print(shop_list)