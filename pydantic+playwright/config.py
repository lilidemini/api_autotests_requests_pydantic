from common.common.base_enums import Environment
from dynaconf import Dynaconf

conf = Dynaconf(
    envvar_prefix=False,
    settings_files=["settings.toml"],
    secrets=".secrets.json",
    environments=True,
    env=Environment.test_pb,
)
