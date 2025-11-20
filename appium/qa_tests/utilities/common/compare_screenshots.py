import hashlib
import io
import math
import os
import time

import allure
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from allure_commons.types import AttachmentType
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from utilities.infra.webdrivers import safe_add_allure_data_text
from conftest import dirname


def get_path(path):
    return os.path.join(dirname, path)


def pad_to(image: Image.Image, size: tuple, fill):
    """
    Функция для паддинга до largest размера
    :param image: изображение, которое нужно вставить
    :param size: размер создаваемого изображения
    :param fill:
    :return:
    """
    canvas = Image.new(mode=image.mode, size=size, color=fill)
    canvas.paste(image, (0, 0))
    return canvas


def check_screenshots_identical(im_basic, path_test, allowed_diff=15):
    md5hash = hashlib.md5(im_basic.tobytes()).hexdigest()
    md5hash_new = hashlib.md5(Image.open(get_path(path_test)).tobytes()).hexdigest()
    if md5hash != md5hash_new:
        diff_amount = rms(im_basic, path_test)
        print(f'Current diff {diff_amount}')
        if diff_amount < allowed_diff:
            safe_add_allure_data_text(
                data=f'Незначительная разница RMS: {diff_amount} (меньше {allowed_diff})', header='Screenshot check'
            )
            return True
    return md5hash == md5hash_new


def rms(im_basic, path_test):
    """
    Функция вычисляет корень из среднего квадратичного (RMS) различия между двумя изображениями.
    Чем меньше возвращаемое значение, тем ближе изображения (0 = абсолютно одинаковы).
    :param im_basic: изображение из папки basic
    :param path_test: скриншот из теста
    :return:
    """
    # Приводим оба изображения к одному режиму (L)
    im1 = im_basic
    im2 = Image.open(get_path(path_test))

    im1 = im1.convert('L')
    im2 = im2.convert('L')

    h = ImageChops.difference(im1, im2).histogram()
    pixels = float(im1.size[0]) * im1.size[1]
    sq = sum(count * (i**2) for i, count in enumerate(h))

    return math.sqrt(sq / pixels)


def deep_screenshots_difference(im_basic: Image.Image, path_test: str):
    """
    Сравнивает два изображения, прикрепляет в allure:
      - PNG с подсветкой различий (красным наложением, сила наложения пропорциональна величине различия),
      - GIF, переключающийся между исходными изображениями.
    Бросает AssertionError с error_text, если обнаружены различия.
    """
    error_text = 'Screenshots are different, difference.png generated'

    im1 = im_basic.copy()
    with Image.open(get_path(path_test)) as im2_orig:
        im2 = im2_orig.copy()

    if (im1.mode != im2.mode) or (im1.getbands() != im2.getbands()):  # or (im1.size != im2.size) \
        raise AssertionError('Screenshot files are different!')

    if 'A' in im1.mode:  # режим с альфа-каналом
        # создаём пустой (прозрачный) фон
        bg_color = (0, 0, 0, 0)
    else:
        # для простоты — чёрный фон
        if im1.mode == 'RGB':
            bg_color = (0, 0, 0)
        else:
            # если неожиданный режим — конвертируем к RGB и используем чёрный фон
            im1 = im1.convert('RGB')
            im2 = im2.convert('RGB')
            bg_color = (0, 0, 0)

    if im1.size != im2.size:
        max_w = max(im1.width, im2.width)
        max_h = max(im1.height, im2.height)
        largest = (max_w, max_h)

        if im1.size[0] * im1.size[1] >= im2.size[0] * im2.size[1]:
            im2 = pad_to(im2, largest, bg_color)
        else:
            im1 = pad_to(im1, largest, bg_color)
    else:
        largest = im1.size

    # Создаём разницу по каналам
    diff = ImageChops.difference(im1, im2)

    # Получаем "интенсивность" различий в виде градаций серого (0..255).
    # Можно использовать максимум по каналам вместо суммы — здесь convert('L') реализует стандартную
    # взвешенную конвертацию к яркости, что удобно для визуализации.
    diff_gray = diff.convert('L')

    # Создаём красное наложение с альфа-каналом, где альфа = интенсивность различия.
    # Преобразуем исходное изображение в RGBA для корректной композитной операции.
    base_rgba = im1.convert('RGBA')
    red_overlay = Image.new('RGBA', largest, (255, 0, 0, 0))

    # Используем diff_gray как маску прозрачности: чем сильнее разница, тем непрозрачнее красный.
    # Для более выраженного эффекта можно усилить mask (например, через ImageEnhance) — здесь оставим прямо.
    mask = diff_gray  # L-канал: 0..255
    # Собираем альфу в канал наложения
    red_overlay.putalpha(mask)

    # Композит: поверх оригинала накладываем красный с прозрачностью, пропорциональной различию.
    highlighted = Image.alpha_composite(base_rgba, red_overlay)

    # Прикрепляем PNG с подсветкой в allure
    buf = io.BytesIO()
    highlighted.save(buf, format='PNG')
    allure.attach(buf.getvalue(), name='Difference', attachment_type=AttachmentType.PNG)
    buf.close()

    # Генерируем GIF из двух кадров (им1 -> им2) для наглядной смены
    # Конвертируем кадры к одинаковому формату, подходящему для GIF (P или RGBA -> convert mode автоматически)
    frame1 = im1.convert('RGBA')
    frame2 = im2.convert('RGBA')

    gif_buf = io.BytesIO()
    # Для GIF лучше сохранить как palette (P) — Pillow сделает это автоматически при save(format='GIF')
    # Сохраняем первый кадр, добавляя второй
    frame1.save(gif_buf, format='GIF', save_all=True, append_images=[frame2], duration=250, loop=0)
    allure.attach(gif_buf.getvalue(), name='GIF difference', attachment_type=AttachmentType.GIF)
    gif_buf.close()

    raise AssertionError(error_text)


def adaptive_screenshot(element, name, borders=None, polygon_borders=None, adaptive_snapshots=None):
    """
    В этом методе borders и polygon_borders позволяют обрезать полученное изображение.
    borders - принимает 4 координаты и позволяет обрезать прямоугольную область.
    polygon_borders - позволяет обрезать изображение по произвольному многоугольнику с более чем четырьмя углами,
                    координаты указываются в формате [(x, y), (x1, y1), ..., (xn, yn)].
    """
    if adaptive_snapshots is None:
        adaptive_snapshots = 20
    if not getattr(element, 'screenshot_as_png', False):
        element = WebDriverWait(element.driver, 100).until(EC.presence_of_element_located(element.locator))
    raw_screenshots = {}
    for i in range(adaptive_snapshots):
        screenshot = element.screenshot_as_png
        raw_screenshots[screenshot] = 0 if screenshot not in raw_screenshots.keys() else raw_screenshots[screenshot] + 1
        time.sleep(0.1)
    screenshot, _ = sorted(raw_screenshots.items(), key=lambda item: item[1])[-1]
    path = get_path(name)
    with open(path, 'wb+') as f:
        f.write(screenshot)
    if borders:
        img = Image.open(path)
        new = img.crop(borders)
        new.save(path)
    elif polygon_borders:
        img = Image.open(path)
        # Создаем маску
        mask = Image.new('L', img.size, 0)
        draw = ImageDraw.Draw(mask)
        draw.polygon(polygon_borders, fill=255)
        # Находим bounding box полигона
        np_mask = np.array(mask)
        coords = np.where(np_mask == 255)
        min_y, max_y = min(coords[0]), max(coords[0]) + 1
        min_x, max_x = min(coords[1]), max(coords[1]) + 1
        # Обрезаем изображение и маску
        img_cropped = img.crop((min_x, min_y, max_x, max_y))
        mask_cropped = mask.crop((min_x, min_y, max_x, max_y))
        # Применяем маску (удаляем всё вне полигона)
        new = Image.new('RGBA', img_cropped.size, (0, 0, 0, 0))
        new.paste(img_cropped, (0, 0), mask_cropped)
        # Сохраняем результат
        path = get_path(name)
        new.save(path)


def make_screenshot(
    obj, filename, basic=False, borders=None, polygon_borders=None, adaptive_snapshots=None, path_override=None
):
    subfolder = 'basic' if basic else 'test'
    p = f'data/screenshot_tests_files/{subfolder}/' if not path_override else path_override
    path = get_path(os.path.join(p, '/'.join(filename.split('/')[:-1])))
    os.makedirs(path, exist_ok=True)
    return adaptive_screenshot(
        obj,
        f'data/screenshot_tests_files/{subfolder}/{filename}' if not path_override else f'{path_override}/{filename}',
        borders=borders,
        polygon_borders=polygon_borders,
        adaptive_snapshots=adaptive_snapshots,
    )


def check_screenshots(
    obj, filename, first_run=False, borders=None, polygon_borders=None, adaptive_snapshots=None, allowed_diff=15
):
    games_service = obj._parent.games_service
    filename = f'{games_service}/{filename}'
    try:
        upd_scr_flag = obj._parent.update_screenshots_flag or getattr(obj.driver, 'update_screenshots_flag')
    except:
        upd_scr_flag = False
    if upd_scr_flag or first_run:
        make_screenshot(
            obj,
            filename,
            basic=True,
            borders=borders,
            polygon_borders=polygon_borders,
            adaptive_snapshots=adaptive_snapshots,
        )
        make_screenshot(
            obj, filename, borders=borders, polygon_borders=polygon_borders, adaptive_snapshots=adaptive_snapshots
        )
        im_basic = Image.open(get_path(f'data/screenshot_tests_files/basic/{filename}'))
        assert check_screenshots_identical(
            im_basic, f'data/screenshot_tests_files/test/{filename}'
        ), deep_screenshots_difference(im_basic, f'data/screenshot_tests_files/test/{filename}')
        if first_run:
            assert False, "First run mode is on"
    im_basic = Image.open(get_path(f'data/screenshot_tests_files/basic/{filename}'))
    make_screenshot(
        obj, filename, borders=borders, polygon_borders=polygon_borders, adaptive_snapshots=adaptive_snapshots
    )
    assert check_screenshots_identical(
        im_basic, f'data/screenshot_tests_files/test/{filename}', allowed_diff=allowed_diff
    ), deep_screenshots_difference(im_basic, f'data/screenshot_tests_files/test/{filename}')


def crop_screenshot(box):
    def decorator(fn):
        def wrapper(obj, name):
            fn(obj, name)
            path = get_path(name)
            img = Image.open(path)
            new = img.crop(box)
            new.save(path)

        return wrapper

    return decorator
