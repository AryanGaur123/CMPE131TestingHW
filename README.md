# Homework
Name: Aryan Gaur

## Question 1
**Unit test:** A unit test checks a single function or small piece of code to make sure it works as expected. You use unit tests when you want to check if individual parts of your code are correct and handle different inputs properly.

**Integration test:** An integration test checks how different parts of your program work together, like reading a file and processing the data. You can use integration tests when you want to make sure that multiple functions or parts of your code interact with eachother correctly.

**Regression test:** A regression test checks that a bug which was fixed does not come back in the future. You use regression tests after fixing a bug to make sure future changes don’t break the fix, and the error does not re appear. 

## Question 2
Pytest discovers tests by looking for files that start with test_ or end with _test.py, and functions that start with test_. A pytest fixture is a reusable setup function that prepares some data or state for your tests; you use fixtures to avoid repeating code and to make tests easier to maintain.

## Pytest features used
- Parametrization (@pytest.mark.parametrize)
- Fixtures (including tmp_path for integration tests)
- Regression test for bug detection
# CMPE131Testing
