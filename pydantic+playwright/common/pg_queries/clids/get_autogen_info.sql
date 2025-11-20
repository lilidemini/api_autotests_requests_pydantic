select distinct soft_id, ac.clid_type_id, ac.is_payable, ac.pay_type
from autogen_clid ac
         join autogen_tag at on ac.autogen_tag_id = at.id
         join autogen_set "as" on "as".id = ac.autogen_set_id
         join yandex_service ys on ac.service_id = ys.id
where ys.id = {service_id};
