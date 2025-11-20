select login
from rights_mrole
         join rights_mroleuser rm on rights_mrole.id = rm.role_id
         join users u on rm.user_id = u.id
where rights_mrole.name = '{role}'
  and u.status = {status_id}
order by random()
limit 5;
