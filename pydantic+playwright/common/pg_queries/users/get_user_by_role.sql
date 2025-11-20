select login
from rights_mrole
         join rights_mroleuser rm on rights_mrole.id = rm.role_id
         join users u on rm.user_id = u.id
         join auto_distribution_application ada on u.id = ada.user_id
         join auto_distribution_review adr on ada.id = adr.application_id
where u.status = {status_id}
  and rights_mrole.name = '{role}'
  and adr.reject_type_id is null
  and u.id not in {blacklist}
order by random() limit 5;
