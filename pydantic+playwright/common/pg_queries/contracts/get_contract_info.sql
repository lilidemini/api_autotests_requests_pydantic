select c.contract_start_dt_actual, c.contract_end_dt_actual
from users u
         join contract c on u.id = c.user_id
         join group_offers go on c.external_id = go.external_id
where c.external_id = '{contract_id}'
order by c.id desc
