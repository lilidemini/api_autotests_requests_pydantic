select u.login, ap.id
from onboarding_place_timeline opt
    join onboarding_timeline_type ott on ott.id = opt.timeline_type_id
    join audi_places ap on ap.id=opt.place_id
    join users u on u.id = ap.user_id
    join auto_distribution_application ada on ada.partner_place_id = ap.id
    join auto_distribution_sub_application adsa on adsa.application_id = ada.id
    join auto_distribution_sub_review adsr on adsr.sub_application_id = adsa.id
where opt.timeline_state_id = {timeline_state_id}
    and ap.registered_from_cpa = true
    and ada.place_status_id = 3
    and ada.yandex_service_id = {service_id}
    and adsr.accepted = true
    and ott.trial = {is_trial}
    and ott.service_id = {service_id}
order by random()
limit 5;
