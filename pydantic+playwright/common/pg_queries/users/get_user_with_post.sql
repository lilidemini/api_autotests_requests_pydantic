select u.login, post.id
from cpa_post post
    join audi_places ap on ap.id = post.place_id
    join auto_distribution_application ada on ada.partner_place_id = ap.id
    join users u on u.id = ap.user_id
where post.scenario_type = {scenario_type}
    and post.status_id = {post_status}
    and post.deleted_at is null
    and post.is_total = false
    and post.created_obj_at >= CURRENT_DATE - interval '10 days'
    and post.is_social_deleted = false
    and ap.type_place_id = {type_place_id}
    and ada.yandex_service_id = {service}
    and ada.place_status_id = 3
    and (post.status_id = 1 or post.post_link is not null)
    and u.login in (select distinct u.login
                    from users u
                        join auto_distribution_application ada on ada.user_id = u.id
                        join cpa_post post on post.place_id = ada.partner_place_id
                    where ada.yandex_service_id = 146 and post.deleted_at is null
                    group by u.login
                    having count(case when post.status_id = 1 then post.id end) <= 10)
order by random()
limit 5;
