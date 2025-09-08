import pytest
from alttester import AltDriver, By

@pytest.fixture(scope="module")
def driver():
    d = AltDriver(host="127.0.0.1", port=13000, app_name="__default__")
    yield d
    d.stop()

def test_counter_increases_when_button_pressed(driver):
    count_label = driver.wait_for_object(By.PATH, "//Canvas/Count", timeout=10)
    start_value = int(count_label.get_text())
    btn = driver.wait_for_object(By.PATH, "//Canvas/SubmitButton", timeout=10)
    btn.tap()
    new_value = int(count_label.get_text())
    assert new_value == start_value + 1

def test_counter_exactly_10_after_10_presses(driver):
    count_label = driver.wait_for_object(By.PATH, "//Canvas/Count", timeout=10)
    start_value = int(count_label.get_text())
    btn = driver.wait_for_object(By.PATH, "//Canvas/SubmitButton", timeout=10)
    for _ in range(10):
        btn.tap()
    new_value = int(count_label.get_text())
    assert new_value == start_value + 10
