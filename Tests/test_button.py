import pytest
from alttester import AltDriver, By

@pytest.fixture(scope="module")
def driver():
    d = AltDriver(host="127.0.0.1", port=13000, app_name="__default__")
    yield d
    d.stop()

def test_button_is_interactable(driver):
    btn = driver.wait_for_object(By.PATH, "//Canvas/SubmitButton", timeout=20)

    is_interactable = btn.get_component_property(
        "UnityEngine.UI.Button",
        "interactable",
        "UnityEngine.UI",
    )
    assert is_interactable is True
