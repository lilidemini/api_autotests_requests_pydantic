select u.login
from users u
    join contract c on c.user_id = u.id
    join distribution_dict_firm f on f.id = c.firm_id
    join rights_mroleuser rm on rm.user_id = u.id
where u.status=1
    and c.test_mode=0
    and rm.role_id = 347
    and u.account_closed = false
    and u.deleted = false
    and c.contract_end_dt_actual is null
    and (
        select c2.contract_end_dt_actual
        from contract c2
        where c2.contract_id=c.contract_id_parent
        limit 1
    ) is null
group by u.login
having count(distinct c.external_id) = 1
order by random()
limit 5;
