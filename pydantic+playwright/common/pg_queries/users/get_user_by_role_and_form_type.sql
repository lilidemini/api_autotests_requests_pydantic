select u.login
from rights_mrole rm
         join rights_mroleuser rmu on rm.id = rmu.role_id
         join users u on rmu.user_id = u.id
         join signup_form sf on sf.user_id = u.id
where rm.name = '{role}'
  and u.status = {status_id}
  and sf.form_type_id = {form_type_id}
order by random()
limit 5;
