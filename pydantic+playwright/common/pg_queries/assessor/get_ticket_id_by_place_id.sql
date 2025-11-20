select adsa.ticket_id
from auto_distribution_sub_application adsa
         join auto_distribution_application ada on ada.id = adsa.application_id
         join users u on u.id = ada.user_id
         join audi_places ap on ap.id = ada.partner_place_id
where u.login = '{user_login}'
  and adsa.partner_program_id = {service}
  and ap.id = {place_id};
