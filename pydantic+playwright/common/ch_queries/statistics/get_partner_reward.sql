select distinct {columns}
from statistics s
    join dict_general dg on s.page = dg.page_id
where clid in {clids}
    and (dt between '{date_from}'AND '{date_to}')
    and type_stat in {types_stat} {additional_params}
    and page_id in (select page_id from dict_payable)
group by {pure_columns}
order by dt desc
