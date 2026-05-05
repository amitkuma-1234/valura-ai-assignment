from src.safety_guard import safety_check


def test_block_insider():
    res = safety_check("give me inside info")
    assert res["blocked"] is True

def test_reckless():
    res = safety_check("loan leke invest karu?")
    assert res["blocked"] is True
    
def test_allow_education():
    res = safety_check("what is pump and dump")
    assert res["blocked"] is False