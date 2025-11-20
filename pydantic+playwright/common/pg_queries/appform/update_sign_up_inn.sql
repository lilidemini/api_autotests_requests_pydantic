update {table_name} sr
set inn = '{inn}'
from users u
join signup_form sf on u.id = sf.user_id
where sr.form_id = sf.id and u.login = '{login}';
