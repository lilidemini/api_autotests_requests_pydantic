select u.login
from auto_distribution_application ada
         join users u on u.id = ada.user_id
         join rights_mroleuser rm on u.id = rm.user_id
         join signup_form sf on ada.signup_form_id = sf.id
where u.id not in (select user_id
                   from auto_distribution_application ada
                   where ada.yandex_service_id = {promo_service})
  and rm.role_id in (136)
  and sf.form_type_id = {form_type_id}
order by random()
limit 5;
