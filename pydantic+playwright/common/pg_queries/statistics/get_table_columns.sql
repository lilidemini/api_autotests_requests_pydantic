select ro.name from ready_report_block_fields rrbf
join rights_objects ro on ro.id = rrbf.field_id
join stats_models_metrics_definition s on s.id  = rrbf.field_id
where rrbf.enabled = true and rrbf.block_id = (select hash from ready_report_blocks
						                       where slug like '%{table}#%{login}%');
