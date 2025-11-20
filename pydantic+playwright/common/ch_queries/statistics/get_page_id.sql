select distinct page_id
from statistics s
    join dict_general dg on s.page = dg.page_id
where clid in {clids} and (dt between '{date_from}'and '{date_to}');
