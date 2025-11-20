select u.login
from auto_distribution_application ada
         join users u on u.id = ada.user_id
         join rights_mroleuser rm on u.id = rm.user_id
where ada.yandex_service_id = {service} and rm.role_id in (136)
order by random()
limit 5;
