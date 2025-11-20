select distinct clids.clid
from distribution_clids clids
        left join distribution_pageid pages on pages.page_id = clids.page_id
        left join distribution_contract_tag tags on tags.id = pages.contract_tag_id
        left join users on users.id = tags.user_id
        left join autogen_tag_log tag_logs on tags.id = tag_logs.logged_id
        left join autogen_session sessions on tag_logs.session_id = sessions.id
        left join distribution_dict_clid_type ddct on clids.clid_type_id  = ddct.id
        left join auto_distribution_application ada on ada.user_id = users.id
        left join contract c on users.id = c.user_id
        left join group_offers go on c.external_id = go.external_id
where users.login  = '{login}' and (
    (ada.is_trial = true and ada.yandex_service_id ={service_id}) or (go.yandex_service_id = {service_id})
)
