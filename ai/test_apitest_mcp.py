"""API test for a single Fake Store product, using Playwright's request client."""
import json

import pytest
from playwright.sync_api import APIRequestContext, Playwright

ENDPOINT = "https://fakestoreapi.com/products/1"
REQUIRED_KEYS = {"id", "title", "price", "category", "description"}
EXPECTED_VALUES = {"id": 1, "price": 109.95, "category": "men's clothing"}


@pytest.fixture(scope="session")
def api_request(playwright: Playwright):
    context: APIRequestContext = playwright.request.new_context()
    yield context
    context.dispose()


def test_get_product_details(api_request: APIRequestContext):
    response = api_request.get(ENDPOINT)
    assert response.status == 200, (
        f"Expected 200, got {response.status}: {response.text()[:500]}"
    )

    body = response.json()
    print(f"\nResponse body:\n{json.dumps(body, indent=2, ensure_ascii=False)}")

    missing = REQUIRED_KEYS - body.keys()
    assert not missing, f"Missing keys in response: {sorted(missing)}"

    actual = {key: body[key] for key in EXPECTED_VALUES}
    assert actual == EXPECTED_VALUES


PRODUCTS_URL = "https://fakestoreapi.com/products"
INVALID_IDS = ["0", "-1", "9999", "abc", "1.5"]


@pytest.mark.parametrize(
    ("product_id", "price", "category"),
    [
        (2, 22.3, "men's clothing"),
        (5, 695, "jewelery"),  # the API spells it this way
        (14, 999.99, "electronics"),
        (20, 12.99, "women's clothing"),
    ],
)
def test_get_product_by_id(api_request: APIRequestContext, product_id, price, category):
    response = api_request.get(f"{PRODUCTS_URL}/{product_id}")
    assert response.status == 200

    body = response.json()
    missing = REQUIRED_KEYS - body.keys()
    assert not missing, f"Missing keys in response: {sorted(missing)}"
    assert (body["id"], body["price"], body["category"]) == (product_id, price, category)
    assert body["title"].strip(), "Title is empty"


@pytest.mark.parametrize("invalid_id", INVALID_IDS)
def test_invalid_id_returns_no_product(api_request: APIRequestContext, invalid_id):
    response = api_request.get(f"{PRODUCTS_URL}/{invalid_id}")
    assert response.text().strip() in ("", "null"), (
        f"Expected no product, got: {response.text()[:500]}"
    )


@pytest.mark.xfail(
    raises=AssertionError,
    strict=True,
    reason="API defect: an invalid product ID returns 200 with an empty body",
)
@pytest.mark.parametrize("invalid_id", INVALID_IDS)
def test_invalid_id_returns_client_error(api_request: APIRequestContext, invalid_id):
    response = api_request.get(f"{PRODUCTS_URL}/{invalid_id}")
    assert response.status in (400, 404), f"Expected 400 or 404, got {response.status}"
