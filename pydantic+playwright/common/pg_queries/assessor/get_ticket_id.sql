select ticket_id
from audi_placelink apl
         join audi_places ap on apl.id = ap.linkobj_id
where apl.link in ('{places_links_str}')
order by ap.id desc;
