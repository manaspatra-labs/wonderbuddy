from wonderbuddy.config.catalogue import eligible_catalogue
from wonderbuddy.domain.rules.age_rules import get_age_profile

def test_all_age_profiles_exist():
    assert get_age_profile("6-8").label == "Young Explorers"
    assert get_age_profile("9-12").label == "Curious Explorers"
    assert get_age_profile("13-16").label == "Young Thinkers"

def test_catalogue_filters_topics_by_age():
    young = eligible_catalogue("6-8")
    assert any(s["name"] == "World Knowledge" for s in young)
    assert not any(t["name"] == "Artificial Intelligence" for s in young for t in s["topics"])
    older = eligible_catalogue("13-16")
    assert any(t["name"] == "Artificial Intelligence" for s in older for t in s["topics"])
