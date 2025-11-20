select cfo.*
from users u
	join auto_distribution_application ada on ada.user_id = u.id
	join contract_form_offer cfo on cfo.audi_application_id =ada.id
where u.login ='{login}'
