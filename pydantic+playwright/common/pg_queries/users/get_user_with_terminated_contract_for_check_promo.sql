select u.login
from contract
         join group_offers go on contract.contract_id = go.balance_id
         join signup_form sf on contract.user_id = sf.user_id
         join users u on contract.user_id = u.id
         join rights_mroleuser rm on u.id = rm.user_id
where contract.contract_type = 7
  and sf.form_type_id = {form_type_id}
  and contract_end_dt_actual is not null
  and u.id not in (
    select user_id from auto_distribution_application ada where ada.yandex_service_id = {promo_service}
    )
  and u.id not in (
    select user_id from distribution_notifications
    join distribution_dict_notify_type ddnt
    on distribution_notifications.notification_type_id = ddnt.id
    where ddnt.caption_en like 'SELECT_%'
  and is_read = true
    )
  and u.id in (
    select distinct ap.user_id from auto_distribution_application join audi_places ap on auto_distribution_application.partner_place_id = ap.id
    where type_place_id in (
    select type_place_id from audi_place_criterion where service_id = {promo_service}
    )
    )
  and rm.role_id in (136)
GROUP BY u.login, contract_end_dt_actual
having string_agg(go.yandex_service_id::varchar (8), ', ' order by go.yandex_service_id) = '{services}'
order by random()
limit 5;
