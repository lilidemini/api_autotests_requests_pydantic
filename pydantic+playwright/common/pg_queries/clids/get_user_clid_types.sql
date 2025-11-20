select distinct ddct.id, ddct.caption_ru
from distribution_clids clids
        left join distribution_pageid pages on pages.page_id = clids.page_id
        left join distribution_contract_tag tags on tags.id = pages.contract_tag_id
        left join users on users.id = tags.user_id
        left join autogen_tag_log tag_logs on tags.id = tag_logs.logged_id
        left join autogen_session sessions on tag_logs.session_id = sessions.id
        left join auto_distribution_application apps on sessions.application_id = apps.id
        left join distribution_dict_clid_type ddct on clids.clid_type_id  = ddct.id
where users.login  = '{login}' and apps.yandex_service_id = {service_id};
