select sets.soft_id,
       clids.clid_type_id,
       pages.is_payable,
       string_agg(da.pay_type_id::varchar(8), ',')
from users u
         join distribution_contract_tag tags on u.id = tags.user_id
         join distribution_pageid pages on tags.id = pages.contract_tag_id
         join distribution_clids clids on pages.page_id = clids.page_id
         join distribution_set sets on clids.set_id = sets.id
         join distribution_pageid_paid_attribute da on pages.page_id = da.page_id
         join auto_distribution_application ada on u.id = ada.user_id
where u.login = '{login}'
  and ada.yandex_service_id = {service_id}
group by sets.soft_id, clids.clid_type_id, pages.is_payable
order by clid_type_id;
