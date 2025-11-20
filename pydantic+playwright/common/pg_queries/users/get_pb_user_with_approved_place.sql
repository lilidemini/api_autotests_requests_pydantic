select u.login, ap.id
from users u
    join rights_mroleuser rm on rm.user_id = u.id
    join audi_places ap on ap.user_id = u.id
    join auto_distribution_application ada on ada.partner_place_id = ap.id
    join auto_distribution_sub_application adsa on adsa.application_id = ada.id
    join auto_distribution_sub_review adsr on adsr.sub_application_id = adsa.id
where ap.type_place_id = {type_place_id}
    and rm.role_id = 878
    and ap.registered_from_cpa is true
    and ada.yandex_service_id = {service}
    and ada.place_status_id = 3
    and adsr.accepted = true
order by random()
limit 5;
