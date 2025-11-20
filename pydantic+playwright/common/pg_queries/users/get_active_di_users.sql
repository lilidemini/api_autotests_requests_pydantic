select login
from users
    join audi_places ap on ap.user_id = users.id
where status != 1
    and account_closed = false
    and deleted = false
    and users.id not in {blacklist}
    and ap.registered_from_cpa = false
order by random()
limit {users_count}
