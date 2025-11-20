select u.login
from users u
    join signup_form sf on sf.user_id =u.id
    join auto_distribution_application ada on ada.user_id = u.id
    join auto_distribution_review adr on adr.application_id = ada.id
    join signup_residentlegalblock sr on sr.form_id = sf.id
where u.account_closed = false
    and u.deleted = false
    and ada.is_trial = true
    and adr.accepted = true
    and sf.is_closed = false
    and sf.is_ord_filled = {is_ord_filled}
    and sf.state = {state}
    and sf.form_type_id = {form_type}
    and sr.legal_form_id = {legal_form}
    and sf.signup_site = {signup_site}
order by random()
limit 5;
