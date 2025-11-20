select ap.id
from audi_places ap
         join users u on u.id = ap.user_id
 where u.login = '{login}';
