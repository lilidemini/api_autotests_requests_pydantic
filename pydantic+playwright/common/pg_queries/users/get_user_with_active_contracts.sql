select u.login
from contract
         join group_offers go on contract.contract_id = go.balance_id
         join users u on contract.user_id = u.id
where contract_type = 7
    and u.status != 1
    and u.account_closed = false
    and u.deleted = false
group by u.login
having string_agg(go.yandex_service_id::varchar (8), ', ' order by go.yandex_service_id) = '{services}'
    and count(distinct contract.external_id) = {contracts_count}
    and count(contract.contract_end_dt_actual) = 0
order by random()
limit 5
