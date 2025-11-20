from data.services_config_data import ServiceNames

DOMAIN_FONTS = {
    ServiceNames.YANDEX: [f'"YS Text" "normal" "{font_size}" "loaded"' for font_size in ['400', '500', '700']],
    ServiceNames.PLAYHOP: [
        '"Inter" "normal" "400" "loaded"',
        '"Inter" "normal" "500" "loaded"',
        '"Inter" "normal" "600" "loaded"',
        '"Roboto" "normal" "400" "loaded"',
        '"Roboto" "normal" "500" "loaded"',
    ],
}
