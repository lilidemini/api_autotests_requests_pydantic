select distinct go.external_id
from group_offers go
    join contract c on c.external_id = go.external_id
    join users u on c.user_id = u.id
where u.login ='{login}' and go.hide_for_resign = false
