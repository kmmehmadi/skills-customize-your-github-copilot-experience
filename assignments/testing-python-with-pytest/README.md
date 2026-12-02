# 📘 Assignment: Testing Python with pytest

## 🎯 Objective

Write automated tests for Python functions using pytest. Practice checking normal results, edge cases, multiple inputs, and expected errors.

## 📝 Tasks

### 🛠️ Write Your First Tests

#### Description

Run the example test, then add tests for the `add()` and `is_even()` functions in `math_utils.py`.

#### Requirements

Completed test suite should:
- Use pytest test functions whose names begin with `test_`
- Check `add()` with positive and negative numbers
- Check `is_even()` with both even and odd numbers
- Run successfully with `python -m pytest`

### 🛠️ Test Multiple Inputs

#### Description

Use `pytest.mark.parametrize` to check `is_even()` with several values in one test function.

#### Requirements

Completed test suite should:
- Include at least four input and expected-result pairs
- Cover zero, positive, and negative integers
- Report each parameterized case as a separate test

### 🛠️ Check Expected Errors

#### Description

Test that `divide()` raises the expected exception when its divisor is zero.

#### Requirements

Completed test suite should:
- Use `pytest.raises` to check for `ZeroDivisionError`
- Confirm `divide()` returns the expected result for a valid division
- Pass all tests when run with `python -m pytest`

## 🚀 Getting Started

Install pytest if it is not already available:

```bash
python -m pip install pytest
```

Run the tests from this assignment directory:

```bash
python -m pytest
```
