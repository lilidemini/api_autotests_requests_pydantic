select u.login
from users u
    join audi_places ap on ap.user_id = u.id
    join auto_distribution_application ada on ada.partner_place_id = ap.id
    left join cpa_post post on ap.id = post.place_id
where ap.type_place_id = {type_place_id}
    and ada.yandex_service_id = {service}
    and ada.place_status_id = 3
    and post.status_id = {post_status_id}
    and post.deleted_at is null
    and post.is_social_deleted = false
    and post.id is not null
    and not exists (select post.id from cpa_post post
    				where place_id = ap.id
    				and status_id = 4)
order by random()
limit 5;
