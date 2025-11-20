select u.login, ap.id
from rights_mroleuser rm
    join users u on rm.user_id = u.id
    join audi_places ap on ap.user_id = u.id
    join auto_distribution_application ada on ada.partner_place_id  = ap.id
where ap.registered_from_cpa = false
    and rm.role_id = {role_id}
    and ap.type_place_id = {type_place_id}
    and ap.ownership_check_status_id = 3
    and ada.place_status_id != 5
group by u.login, ap.id
having {service_id} != ALL(ARRAY_AGG(ada.yandex_service_id))
order by random()
limit 5
