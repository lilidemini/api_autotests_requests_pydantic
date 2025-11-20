from common.common.base_enums import Platform

POSTS_FILTERS = dict(
    all="все посты",
    approved="принятые",
    in_progress="на модерации",
    rejected="отклоненные",
)

COMMON_DATA = dict(
    title="История постов для",
    all_places="всех площадок",
    filters=POSTS_FILTERS,
    open_post_link_btn="Открыть",
    post_details_btn="Детали поста",
    show_more_links="Посмотреть {links_count} {plural_form} поста",
    post_details_title="Рекламный пост для{place_name}",
    images_title="Изображения",
    images_checkbox="Маркировать изображения",
    law_info="Маркировка рекламы меткой «Реклама. Информация о рекламодателе "
    "по ссылке» обязательна в соответствии с законом «О рекламе»",
    law_input="Реклама. Информация о рекламодателе по ссылке",
    preview_title="Примерно так будет выглядеть ваш пост",
    back_to_posts_btn="Перейти в историю постов",
    deleting_post_modal_title="Удаление поста",
    deleting_post_modal_subtitle="При удалении поста все ссылки в нем "
    "становятся неактивными. Продолжить?",
    delete_post_btn="Удалить пост",
    delete_btn="Удалить",
    cancel_btn="Отмена",
    duplicate_post_btn="Дублировать пост",
    no_posts_title="Посты не найдены",
)


class PostsTestData:
    def __init__(self, platform: Platform):
        self.test_data = {
            Platform.MOBILE: COMMON_DATA
            | {
                "input_placeholder": "Поиск",
                "filters": {k: v.capitalize() for k, v in POSTS_FILTERS.items()},
                "status_block_count": 2,
                "preview": "Предпросмотр",
            },
            Platform.DESKTOP: COMMON_DATA
            | {
                "input_placeholder": "Поиск по ссылке на пост или названию магазина/товара",
                "filters": POSTS_FILTERS,
                "status_block_count": 1,
            },
        }[platform]
