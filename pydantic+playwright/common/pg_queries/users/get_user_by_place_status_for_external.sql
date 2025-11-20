select u.login
from users u
    join auto_distribution_application ada on u.id = ada.user_id
    join audi_places ap on ap.user_id = u.id
where ada.place_status_id = {status_id}
    and ada.yandex_service_id = {service_id}
    and ap.registered_from_cpa is false
    and ap.type_place_id not in (13, 23, 30, 31)
    and account_closed = false
    and deleted = false
group by u.login
having count(distinct ap.id) < 4
order by random()
limit 15
