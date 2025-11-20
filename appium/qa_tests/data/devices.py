from collections import namedtuple

from data.user_agents.devices import DEVICES_USER_AGENTS

Device = namedtuple('device', 'width height pixel_ratio user_agent')
mobile_device_data = Device(width=360, height=720, pixel_ratio=3.0, user_agent=DEVICES_USER_AGENTS['mobile'])
mobile_ios_device_data = Device(width=360, height=720, pixel_ratio=3.0, user_agent=DEVICES_USER_AGENTS['mobile_ios'])
mobile_device_mini_data = Device(width=360, height=667, pixel_ratio=3.0, user_agent=DEVICES_USER_AGENTS['mobile'])
mobile_no_stcky_below_border_screen_resolution_data = Device(
    width=360, height=669, pixel_ratio=3.0, user_agent=DEVICES_USER_AGENTS['mobile']
)
mobile_stcky_on_border_screen_resolution_data = Device(
    width=360, height=700, pixel_ratio=3.0, user_agent=DEVICES_USER_AGENTS['mobile']
)
tablet_device_data = Device(width=712, height=1138, pixel_ratio=3.0, user_agent=DEVICES_USER_AGENTS['tablet'])
