select distinct c.currency_id
from users u
    join contract c on u.id = c.user_id
where u.login ='{login}'
