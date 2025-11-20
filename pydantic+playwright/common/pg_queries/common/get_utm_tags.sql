select uu.*
from users_utm uu
    join users u on u.id = uu.user_id
where u.login ='{login}'
