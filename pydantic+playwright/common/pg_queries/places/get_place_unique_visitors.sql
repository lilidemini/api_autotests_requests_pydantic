select distinct dduv.caption_ru
from auto_distribution_application ada
	join audi_places ap on ada.partner_place_id = ap.id
	join distribution_dict_unique_visitors dduv on dduv.id  = ap.unique_visitors_id
where ap.id = {place_id} and ada.yandex_service_id = {service_id}
