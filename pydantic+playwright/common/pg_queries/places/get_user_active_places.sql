select distinct ap.*
from audi_places ap
         join users u on u.id = ap.user_id
         join auto_distribution_application adp on adp.partner_place_id  = ap.id
         join auto_distribution_sub_application adsa on adp.id = adsa.application_id
 where u.login = '{login}' and adp.place_status_id=3 and adsa.was_approve_moderated = true
