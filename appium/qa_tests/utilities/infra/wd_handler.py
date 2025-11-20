import base64


def get_direct_session_id_and_url(full_session_id):
    # INFRADUTY-25645
    # switch from webdriver proxy to direct session use

    split_session_ids = full_session_id.split('--')
    encoded_url = split_session_ids[0]
    new_session_id = split_session_ids[1]

    url = base64.b64decode(encoded_url).decode('utf-8') + '/wd/'
    print(f'SurfWax direct URL: {url}')
    print(f'Session id: {new_session_id}')
    return new_session_id, url
