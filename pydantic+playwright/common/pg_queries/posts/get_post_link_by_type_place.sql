select post_link
from cpa_post p
    join audi_places ap on ap.id = p.place_id
    join users u on u.id = ap.user_id
where p.post_link is not null
    and p.deleted_at is null
    and ap.type_place_id = {type_place_id}
    and u.login {condition} '{login}'
order by random()
limit 5;
