select u.login, clids.clid
from users u
    join audi_places ap on ap.user_id = u.id
    join auto_distribution_application ada on ada.partner_place_id = ap.id
    join distribution_clids clids on ada.id = clids.application_id
    join auto_distribution_sub_application adsa on adsa.application_id = ada.id
    join auto_distribution_sub_review adsr on adsr.sub_application_id = adsa.id
    join signup_form sf on sf.user_id = u.id
where ap.registered_from_cpa is true
    and ada.yandex_service_id = {service_id}
    and ada.is_trial = {is_trial}
    and ada.place_status_id = 3
    and adsr.accepted = true
    and sf.form_type_id = {form_type_id}
order by random()
limit 5;
