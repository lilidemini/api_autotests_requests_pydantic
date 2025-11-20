select u.login
from users u
    join contract c on c.user_id = u.id
    join group_offers go on go.external_id = c.external_id
    join auto_distribution_application ada on ada.user_id = u.id
    join audi_places ap on ap.user_id = u.id
    join signup_form sf on u.id = sf.user_id
    join signup_form_type sft on sft.id  = sf.form_type_id
where c.contract_type = 7
    and c.contract_end_dt_actual is null
    and ap.registered_from_cpa = false
    and go.yandex_service_id != '146'
    and sft.is_resident = {is_resident}
    and u.id not in {blacklist}
group by u.login
having count(distinct go.external_id) = {contracts_number} and count(distinct ada.is_trial)=1
order by random()
limit 5;
