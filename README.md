# Playwright API tests

Tests for `GET /products/{id}` on the [Fake Store API](https://fakestoreapi.com), written with pytest and Playwright's request client. They open no browser, so `playwright install` is not needed.

## What is covered

- **Product details:** status code, required keys and expected values for product 1, with the response body logged.
- **Data-driven:** one product from each category, using `pytest.mark.parametrize`.
- **Negative:** five invalid IDs (`0`, `-1`, `9999`, `abc`, `1.5`) return no product.

## Known API defect

An invalid product ID returns `200` with an empty body instead of `400` or `404`. `test_invalid_id_returns_client_error` records this with `xfail(strict=True)`: the run stays green while the defect exists, and fails once the API is fixed.

## CI

GitHub Actions runs the tests on every push to `main` and on pull requests, and uploads a JUnit report.

## Open and run in PyCharm
<img width="1717" height="817" alt="image" src="https://github.com/user-attachments/assets/8e72745e-48c6-4437-806b-96a58db86757" />


1. **File > Open**, and choose this `playwright-api-tests` folder.
2. **Settings > Python > Interpreter > Add Interpreter > Add Local Interpreter**, and create a virtualenv in `.venv` (in older versions the interpreter page is under *Project*).
3. In the PyCharm terminal: `pip install -r requirements.txt`
4. Run `pytest` in the terminal, or click the green arrow beside `test_get_product_details`.

`pytest.ini` turns on `-s`, so the response body is printed to the console.
