select split_part(slug, '#', 1) as preset_slug, rrb.hash
from ready_report_blocks rrb
where parent_id = (select id
                   from ready_report_blocks
                   where slug like '%{container}%{login}%'
                   order by id desc
                   limit 1);
