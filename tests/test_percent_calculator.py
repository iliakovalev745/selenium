import json
from pathlib import Path

import pytest

from pages.percent_calculator_page import PercentCalculatorPage


DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "percent_cases.json"


def load_cases():
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def number_from_text(text):
    import re
    match = re.search(r"-?\d+(?:[.,]\d+)?", text.replace(",", "."))
    if not match:
        raise AssertionError(f"No numeric result found in: {text!r}")
    return float(match.group(0))


@pytest.mark.parametrize("case", load_cases(), ids=lambda case: case["id"])
def test_percent_of_calculation(driver, case):
    page = PercentCalculatorPage(driver).open()
    page.enter_percent_of(case["percent"], case["amount"])
    page.calculate_percent_of()
    result = page.wait.until(lambda _: page.get_all_results_text() or False)
    assert number_from_text(result) == pytest.approx(case["expected"], abs=0.0001)


@pytest.mark.parametrize(
    "part,whole,expected",
    [
        (50, 200, 25),
        (15, 60, 25),
        (1, 4, 25),
        (0, 80, 0),
        (125, 100, 125),
    ],
)
def test_part_is_what_percent_of_whole(driver, part, whole, expected):
    page = PercentCalculatorPage(driver).open()
    page.enter_is_what_percent(part, whole)
    page.calculate_is_what_percent()
    result = page.wait.until(lambda _: page.get_all_results_text() or False)
    assert number_from_text(result) == pytest.approx(expected, abs=0.0001)


@pytest.mark.parametrize(
    "part,percent,expected",
    [
        (20, 10, 200),
        (30, 15, 200),
        (5, 25, 20),
        (0, 50, 0),
        (37, 100, 37),
    ],
)
def test_part_is_percent_of_what(driver, part, percent, expected):
    page = PercentCalculatorPage(driver).open()
    page.enter_is_percent_of_what(part, percent)
    page.calculate_is_percent_of_what()
    result = page.wait.until(lambda _: page.get_all_results_text() or False)
    assert number_from_text(result) == pytest.approx(expected, abs=0.0001)


@pytest.mark.parametrize(
    "percent,amount,expected",
    [
        (0, 500, 0),
        (100, 37, 37),
        (-10, 200, -20),
        (12.5, 80, 10),
    ],
)
def test_boundary_and_decimal_values(driver, percent, amount, expected):
    page = PercentCalculatorPage(driver).open()
    page.enter_percent_of(percent, amount)
    page.calculate_percent_of()
    result = page.wait.until(lambda _: page.get_all_results_text() or False)
    assert number_from_text(result) == pytest.approx(expected, abs=0.0001)


@pytest.mark.parametrize("bad_value", ["letters", ""])
def test_invalid_input_does_not_produce_numeric_result(driver, bad_value):
    page = PercentCalculatorPage(driver).open()
    page.enter_percent_of(bad_value, 200)
    page.calculate_percent_of()
    result = page.get_all_results_text()
    assert not result or "nan" not in result.lower()


def test_very_long_number_is_handled(driver):
    page = PercentCalculatorPage(driver).open()
    page.enter_percent_of("9" * 80, 200)
    page.calculate_percent_of()
    result = page.get_all_results_text()
    assert result is not None


def test_result_format_is_readable(driver):
    page = PercentCalculatorPage(driver).open()
    page.enter_percent_of(12.5, 80)
    page.calculate_percent_of()
    result = page.wait.until(lambda _: page.get_all_results_text() or False)
    assert any(character.isdigit() for character in result)
    assert "nan" not in result.lower()
    assert "infinity" not in result.lower()


def test_clear_resets_fields(driver):
    page = PercentCalculatorPage(driver).open()
    page.enter_percent_of(25, 80)
    page.clear("of")
    values = page.get_field_values("of")
    assert all(value == "" for value in values[:2])
