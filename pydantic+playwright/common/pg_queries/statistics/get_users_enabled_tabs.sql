select ro.name
from users u
    join ready_report_tabs rr on rr.user_id = u.id
    join rights_objects ro on ro.id = rr.tab_id
where u.login ='{login}' and rr.enabled = true
