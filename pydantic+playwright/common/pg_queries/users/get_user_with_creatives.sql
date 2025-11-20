select u.login
from users u
         join contract c on u.id = c.user_id
where c.contract_type = 7
  and c.contract_id::varchar(8) in (select distinct cr.contract_id
                                    from creatives cr)
  and c.contract_end_dt_actual is null
  and u.id not in {blacklist}
order by random()
limit 5;
