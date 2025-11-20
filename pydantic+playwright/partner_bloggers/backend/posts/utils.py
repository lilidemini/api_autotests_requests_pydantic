from common.common.utills import generate_random_string
from partner_bloggers.backend.posts.constants import CPA_POST_SALT


def salted_hex(post_id: int):
    result = f"{(CPA_POST_SALT + post_id):X}"
    if len(result) % 2 != 0:
        result = f"0{result}"
    return result


def generate_shop_link(url: str):
    return f"{url}/{generate_random_string(length=10)}"
