select u.login
from users u
    join audi_places ap on ap.user_id = u.id
    join auto_distribution_application ada on ada.partner_place_id = ap.id
    left join cpa_post post on post.place_id = ap.id
where ada.yandex_service_id = {service}
    and ada.place_status_id = 3
group by u.login
having count(post.id) = 0
order by random()
limit 5;
