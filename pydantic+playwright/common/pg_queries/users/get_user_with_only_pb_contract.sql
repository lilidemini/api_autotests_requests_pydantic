select u.login
from contract
         join group_offers go on contract.contract_id = go.balance_id
         join users u on contract.user_id = u.id
         join rights_mroleuser rm on u.id = rm.user_id
         join audi_places ap on ap.user_id = u.id
         join auto_distribution_application adp on adp.partner_place_id  = ap.id
where contract_type = 7 and u.status != 1
                        and u.account_closed = false
                        and u.deleted = false
                        and rm.role_id in (878)
                        and adp.place_status_id=3
group by u.login
having 146 = ALL(ARRAY_AGG(go.yandex_service_id))
order by random()
limit 50
