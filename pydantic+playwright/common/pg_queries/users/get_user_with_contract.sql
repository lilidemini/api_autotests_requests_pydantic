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
                        and go.yandex_service_id = {service}
                        and rm.role_id in ({role_id})
                        and adp.place_status_id=3
                        and u.id not in {blacklist}
                        and ap.type_place_id not in (23, 30, 31)
                        and u.newsletter = true
group by u.login, u.created
order by u.created desc
limit 50
