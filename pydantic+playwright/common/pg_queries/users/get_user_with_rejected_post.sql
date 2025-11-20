select u.login, post.id
from cpa_post post
    join cpa_post_reject_reasons reject on reject.cpapost_id = post.id
    join audi_places ap on ap.id = post.place_id
    join auto_distribution_application ada on ada.partner_place_id = ap.id
    join users u on u.id = ap.user_id
where post.id in (
    select cpapost_id
    from cpa_post_reject_reasons
    group by cpapost_id
    having count(cpapost_id) = 1)
    and post.scenario_type = {scenario_type}
    and post.post_link is not null
    and post.status_id = 4
    and post.deleted_at is null
    and post.created_obj_at >= CURRENT_DATE - interval '10 days'
    and reject.mdictcpapostrejecttype_id = {reject_reason}
    and ap.type_place_id = {type_place_id}
    and ada.yandex_service_id = {service}
    and ada.place_status_id = 3
order by random()
limit 5;
