from batch_calculator import process_calculation

def test_add():
	assert process_calculation("add", 2, 3) == ("OK", 5, "")


