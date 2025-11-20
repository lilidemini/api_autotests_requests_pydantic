select id, name, title_ru
from auto_distribution_partner_program
where yandex_service_id = {yandex_service_id}
  and is_active = true;
