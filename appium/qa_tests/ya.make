
PY3TEST()

STYLE_PYTHON()

ALL_PYTEST_SRCS(RECURSIVE tests/
)

ALL_PY_SRCS(RECURSIVE utilities/
    locators/
    pages/
)

NO_CHECK_IMPORTS()

FORK_TEST_FILES()

FORK_SUBTESTS()

SIZE(MEDIUM)

TAG(ya:manual)

PEERDIR(
    contrib/python/allure-pytest
    contrib/python/allure-python-commons
    contrib/python/beautifulsoup4
    contrib/python/furl
    contrib/python/Pillow
    contrib/python/selenium
    contrib/python/ydb
    contrib/python/requests
    kikimr/public/sdk/python/ydb_v3_new_behavior
    library/python/startrek_python_client
    library/python/tvm2
    library/python/tvmauth
)

END()
