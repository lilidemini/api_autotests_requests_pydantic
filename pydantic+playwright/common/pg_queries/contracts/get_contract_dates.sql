select c.contract_start_dt_actual as start_date, c.contract_end_dt_actual as end_date
from users u
         join contract c on u.id = c.user_id
         join group_offers go on c.external_id = go.external_id
where u.login ='{login}' and go.yandex_service_id = {service_id}
group by c.id, c.external_id
order by c.id desc
limit 1;
