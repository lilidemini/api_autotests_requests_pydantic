select accepted
from auto_distribution_review adr
         join auto_distribution_application ada on adr.application_id = ada.id
         join audi_places ap on ada.partner_place_id = ap.id
where ap.name = '{place_name}' and ada.yandex_service_id = {service_id};
