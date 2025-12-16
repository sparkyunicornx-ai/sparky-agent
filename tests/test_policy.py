import pytest
from sparky_agent.core.policy import enforce
from sparky_agent.errors import PolicyError

def test_policy_blocks_price_prediction():
    with pytest.raises(PolicyError):
        enforce("Will this coin pump to 100x?")

def test_policy_allows_tech_question():
    enforce("What is in the changelog?")
