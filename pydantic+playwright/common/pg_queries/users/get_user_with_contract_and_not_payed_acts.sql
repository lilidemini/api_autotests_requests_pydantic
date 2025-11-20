select u.login
from contract
         join group_offers go on contract.contract_id = go.balance_id
         join users u on contract.user_id = u.id
         join acts_last_payment acts on acts.contract_id = contract.contract_id
where contract_type = 7
    and u.status != 1
    and u.account_closed = false
    and u.deleted = false
    and acts.prev_acted_start is not null
group by u.login
having string_agg(go.yandex_service_id::varchar (8), ', ' order by go.yandex_service_id) = '{service}'
    and count(contract.contract_end_dt_actual) = 0
order by random()
limit 10
