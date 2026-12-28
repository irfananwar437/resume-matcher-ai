from src.matcher.data_gen import generate

def test_seed_42_identical_and_counts():
    a=generate(42); b=generate(42)
    assert a==b
    assert [len(x) for x in a]==[300,60,1200]
