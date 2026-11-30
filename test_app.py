from app import calculate_total

def test_calculate_total():
    assert calculate_total(100, 5) == 500

def test_zero_quantity():
    assert calculate_total(100, 0) == 0

print("All application tests passed!")
