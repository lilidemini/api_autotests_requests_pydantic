update cpa_post
set created_obj_at = created_obj_at - interval '11 days'
where id = {post_id};
