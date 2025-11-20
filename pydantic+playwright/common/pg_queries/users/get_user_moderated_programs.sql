select distinct ada.yandex_service_id, adpp.title_ru
from users u
         join auto_distribution_application ada on u.id = ada.user_id
         join auto_distribution_partner_program adpp on ada.yandex_service_id  = adpp.id
where u.login = '{login}' and ada.place_status_id = 3 and ada.agree_timestamp is not null;
