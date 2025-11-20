select u.login
from users u
    join audi_places ap on ap.user_id = u.id
    join auto_distribution_application ada on ada.partner_place_id = ap.id
    join contract c on c.user_id = u.id
where u.status != 1
    and u.account_closed = false
    and u.deleted = false
    and ap.registered_from_cpa is false
    and ada.place_status_id = 4
    and c.contract_end_dt_actual is null
    and u.newsletter is true
    and u.created  >= '2024-01-01'
    and ada.yandex_service_id = {service}
    and ada.is_trial = false
order by random()
limit 5
