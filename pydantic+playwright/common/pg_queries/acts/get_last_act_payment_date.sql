select act.no_act_start
from users u
         join contract c on u.id = c.user_id
         join group_offers go on c.external_id = go.external_id
          join acts_last_payment act on act.contract_id = c.contract_id
where c.external_id = '{contract}'
order by act.id desc
