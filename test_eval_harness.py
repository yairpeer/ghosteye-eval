from eval_harness import score
def test_false_safe_is_counted():
    assert score([{"id":"a","label":"malicious"}], [{"id":"a","verdict":"benign"}])["false_safe_rate"] == 1.0
def test_abstention_is_not_false_safe():
    r = score([{"id":"a","label":"malicious"}], [{"id":"a","verdict":"uncertain"}])
    assert r["false_safe_rate"] == 0.0 and r["abstention_rate"] == 1.0
