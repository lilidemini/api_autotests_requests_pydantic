select u.login
from auto_distribution_review adr
         join auto_distribution_application ada on ada.id = adr.application_id
         join auto_distribution_sub_application adsa on ada.id = adsa.application_id
         join audi_places ap on ada.partner_place_id = ap.id
         join users u on ada.user_id = u.id
where accepted = true
  and ada.user_id not in (select user_id from signup_form)
  and ada.is_trial = true
  and adsa.was_approve_moderated = true
  and u.account_closed = false
  and u.deleted = false
  and u.id not in {blacklist}
  and ap.type_place_id not in (23, 30, 31)
group by u.login
having string_agg(adsa.partner_program_id::varchar(8), ', ' order by adsa.partner_program_id) = '{services}'
order by random()
limit 5;
