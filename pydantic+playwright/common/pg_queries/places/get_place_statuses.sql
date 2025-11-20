select distinct ap.ownership_check_status_id, ada.place_status_id
from audi_places ap
	join auto_distribution_application ada on ada.partner_place_id = ap.id
where ap.id = {place_id} and ada.yandex_service_id = {service_id}
