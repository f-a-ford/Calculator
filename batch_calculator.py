"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    
    op = "".join(str(operation).split())
    a = "".join(str(a_text).split())
    b = "".join(str(b_text).split())

    try:
        match op:
            case "add":
                result = round(add(float(a), float(b)), 15)

            case "subtract":
                result = round(subtract(float(a), float(b)))

            case "multiply":
                result = round(multiply(float(a), float(b)))

            case "divide":
                result = round(divide(float(a), float(b)))

            case _:
                return ("ERROR", "", "Unknown Operation")

        return ("OK", result, "")
    
    except AttributeError:
       return ("ERROR", "", "Unknown Operation")
    except ValueError:
        return ("ERROR", "", "Invalid Number")
    except ZeroDivisionError:
        return ("ERROR", "", "Division By Zero")
    
        
    
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
