select u.login
from audi_places ap
         join users u on u.id = ap.user_id
 where ap.name like '%{place_name}';
