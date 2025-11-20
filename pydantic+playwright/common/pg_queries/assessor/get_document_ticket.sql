select sfr.ticket_id
from signup_form sf
         join users u on sf.user_id = u.id
         join signup_form_review sfr on sf.id = sfr.form_id
where u.login = '{user_login}';
