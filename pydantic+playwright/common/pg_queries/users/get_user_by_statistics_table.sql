select login from users
where id = (select cast(split_part(slug, 'user_id|', 2) as bigint)
            from ready_report_blocks
            where slug like '%{table}%user_id%'
            order by random()
            limit 1);
