select distinct clids.clid, clids.clid_type_id, clids.page_id
from distribution_clids clids
	join auto_distribution_application ada on ada.id = clids.application_id
	join audi_places ap on ada.partner_place_id = ap.id
where ap.id = {place_id} and ada.yandex_service_id = {service_id}
