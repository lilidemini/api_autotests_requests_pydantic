select pages.page_id
from distribution_pageid pages
        left join distribution_contract_tag tags on tags.id = pages.contract_tag_id
        left join users u on u.id = tags.user_id
		left join auto_distribution_application ada on u.id = ada.user_id
where u.login = '{login}' and ada.yandex_service_id = {service_id};
