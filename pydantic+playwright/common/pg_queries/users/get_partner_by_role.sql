select u.login
from rights_mrole
         join rights_mroleuser rm on rights_mrole.id = rm.role_id
         join users u on rm.user_id = u.id
         join contract c on u.id = c.user_id
where u.status = 1
  and rights_mrole.name = '{role}'
  and c.end_dt_actual is null
  and c.test_mode = 0
  and u.id not in {blacklist}
order by random()
limit 5
