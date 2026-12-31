from monitor import find_alerts

def test_alerts_when_file_is_damaged():
    assert find_alerts({"a.txt": "OK"}, {"a.txt": "DAMAGED"}) == ["ALERT a.txt is DAMAGED"]
    
def test_stays_quiet_when_nothing_changes():
    assert find_alerts({"a.txt": "DAMAGED"}, {"a.txt": "DAMAGED"}) == []
    
def test_reports_recovery():
    assert find_alerts({"a.txt": "DAMAGED"}, {"a.txt": "OK"}) == ["RECOVERED a.txt"]
    