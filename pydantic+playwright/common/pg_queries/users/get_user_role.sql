select distinct rights_mrole.name
from rights_mrole
         join rights_mroleuser rm on rights_mrole.id = rm.role_id
         join users u on rm.user_id = u.id
where u.login = '{login}' and rights_mrole.name = '{role}';
