select auts.succeeded
from autogen_session auts
         join auto_distribution_application ada on ada.id = auts.application_id
         join users u on ada.user_id = u.id
where u.login = '{login}'
  and ada.yandex_service_id = {service}
  and succeeded is not null;
