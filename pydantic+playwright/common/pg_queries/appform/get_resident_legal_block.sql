select sr.vat_rate_id, sr.legal_form_id
from users u
    join signup_form sf on sf.user_id = u.id
    join signup_residentlegalblock sr on sr.form_id = sf.id
where u.login='{login}'
