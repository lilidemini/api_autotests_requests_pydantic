import allure


@allure.step('Получение разметки Article из микроразметки')
def get_article_schema_org(parsed_schema_org):
    for item in parsed_schema_org:
        if item.get('@type') == 'Article':
            return item
    raise AssertionError('Не нашли разметку Article в микроразметке')


@allure.step('Получение поля image из разметки Article')
def get_image_field_from_article_schema_org(article_schema):
    images_list = article_schema.get('image', [])
    if images_list:
        return images_list
    else:
        raise AssertionError('Поле image отсутствует или пусто')
