import pytest
from utils.api import PeopleActions
from utils.checking import Checking

@pytest.fixture
def people_actions():
    return PeopleActions()

@pytest.fixture
def check():
    return Checking()