select u.login
from users u
         join contract c on u.id = c.user_id
         join group_offers go on c.external_id = go.external_id
         join auto_distribution_application ada on ada.user_id = u.id
         join signup_form sf on sf.user_id = u.id
where u.status = 3
    and ada.place_status_id = 3
    and u.account_closed = false
    and u.deleted = false
    and u.extra_status {condition} 0
    and go.yandex_service_id = {service}
    and u.id not in {blacklist}
    and sf.state = 100
group by u.login
having count(*) = count(c.contract_end_dt_actual)
order by random()
limit 5;
