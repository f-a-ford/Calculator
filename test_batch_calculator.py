from batch_calculator import process_calculation

def test_add():
	assert process_calculation("add", 2, 3) == ("OK", 5, "")

def test_subtract():
        assert process_calculation("subtract", 3, 2) == ("OK", 1, "")

def test_multiply():
        assert process_calculation("multiply", 2, 3) == ("OK", 6, "")

def test_divide():
        assert process_calculation("divide", 6, 2) == ("OK", 3, "")

def test_unknown_operation():
        assert process_calculation("supercalafragilisticexpialidocious", 3, 2) == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():
        assert process_calculation("add", "E5RAHG", 3) == ("ERROR", "", "INVALID_NUMBER")

def test_division_by_zero():
        assert process_calculation("divide", 230, 0) == ("ERROR", "", "DIVISION_BY_ZERO")


def test_negatives():
        assert process_calculation("add", -2.7, 3) == ("OK", 0.3, "")

def test_white_space():
        assert process_calculation("add", "     3", 4) == ("OK", 7, "")
