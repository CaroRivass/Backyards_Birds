import pytest
from appium import webdriver
from appium.options.common.base import AppiumOptions

@pytest.fixture
def driver():
    options = AppiumOptions()
    options.load_capabilities({
        "platformName": "iOS",
        "appium:platformVersion": "26.1",
        "appium:deviceName": "iPhone 17",
        "appium:automationName": "XCUITest",
        "appium:bundleId": "com.example.apple-samplecode.Backyard-Birds",
        "appium:newCommandTimeout": 3600,
    })

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()
