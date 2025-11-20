select ada.id as application_id, adsa.id as sub_application_id, ada.moderation_out
from auto_distribution_application ada
         join users u on u.id = ada.user_id
         join auto_distribution_sub_application adsa on ada.id = adsa.application_id
where u.login ='{login}'
    and ada.yandex_service_id = {service_id}
    and ada.partner_place_id = {place_id}
