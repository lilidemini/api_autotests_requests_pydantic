select u.login
from rights_mrole
         join rights_mroleuser rm on rights_mrole.id = rm.role_id
         join users u on rm.user_id = u.id
         join auto_distribution_application ada on u.id = ada.user_id
         join auto_distribution_review adr on ada.id = adr.application_id
         join audi_places ap on ap.user_id = u.id
         join contract c on c.user_id = u.id
         join group_offers go on c.external_id = go.external_id
where rights_mrole.name = '{role}'
  and u.status = {status_id}
  and go.yandex_service_id = {service_id}
  and adr.reject_type_id is null
  and c.contract_end_dt_actual is null
  and ap.type_place_id in (14, 15, 16, 17, 18, 26)
order by random()
limit 5;
