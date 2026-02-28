import pytest
from framework.config import Config
from framework.http import HttpClient

@pytest.fixture(scope="session")
def config():
    return Config()

@pytest.fixture(scope="session")
def client(config):
    return HttpClient(config)
