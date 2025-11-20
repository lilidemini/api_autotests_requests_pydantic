insert into cache_invalidate_queue(params)
values ('{{"pattern": "response_cache:{user_id}:{type}:*", "regex_pattern": "response_cache:{user_id}:{type}:.*"}}')
on conflict do nothing
