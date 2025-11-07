from pathlib import Path
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import pytest
import sys
sys.path.append(str(Path(__file__).parent.parent))
from conftest import take_screenshot


appium_server_url = 'http://localhost:4724'

app_path = Path(__file__).parent.parent / 'apps' / 'Android.SauceLabs.Mobile.Sample.app.2.7.1.apk'

desired_caps = {
        'platformName': 'Android',
        'appium:platformVersion': '16.0',
        'appium:deviceName': 'Pixel 9aTest',
        'appium:automationName': 'UiAutomator2',
        'appium:app': str(app_path.absolute()),
        'appium:appPackage': 'com.swaglabsmobileapp',
        'appium:appActivity': 'com.swaglabsmobileapp.MainActivity',
        'appium:autoGrantPermissions': True
    }

@pytest.fixture
def android_driver(request):
    options = UiAutomator2Options().load_capabilities(desired_caps)
    driver = webdriver.Remote(appium_server_url, options=options)
    driver.implicitly_wait(10)
    
    request.node.driver = driver
    
    yield driver
    
    driver.quit()

@pytest.mark.android
def test_android_login(android_driver):
    driver = android_driver

    take_screenshot(driver, "1. Login Page - Initial State")

    username_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Username")
    username_field.send_keys("standard_user")
    
    take_screenshot(driver, "2. After Entering Username")

    password_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Password")
    password_field.send_keys("secret_sauce")
    
    take_screenshot(driver, "3. After Entering Password")

    login_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    login_button.click()
    
    take_screenshot(driver, "4. After Clicking Login Button")

    products_title = driver.find_element(AppiumBy.XPATH, "//*[@text='PRODUCTS']")
    assert products_title.text == "PRODUCTS"
    
    take_screenshot(driver, "5. Products Page - Login Successful")
