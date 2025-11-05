from pathlib import Path
from appium import webdriver
from appium.options.ios import XCUITestOptions
from appium.webdriver.common.appiumby import AppiumBy
import pytest
import sys
sys.path.append(str(Path(__file__).parent.parent))
from conftest import take_screenshot

appium_server_url = 'http://localhost:4723'

app_path = Path(__file__).parent.parent / 'apps' / 'iOS.Simulator.SauceLabs.Mobile.Sample.app.2.7.1.app'

desired_caps = {
        'platformName': 'iOS',
        'appium:platformVersion': '18.6',
        'appium:deviceName': 'iPhone 16',
        'appium:automationName': 'XCUITest',
        'appium:app': str(app_path.absolute()),
        'appium:bundleId': 'com.saucelabs.SwagLabsMobileApp',
        'appium:autoAcceptAlerts': True
    }

@pytest.fixture
def ios_driver(request):
    options = XCUITestOptions().load_capabilities(desired_caps)
    driver = webdriver.Remote(appium_server_url, options=options)
    driver.implicitly_wait(10)
    
    request.node.driver = driver
    
    yield driver
    
    driver.quit()

@pytest.mark.ios
def test_ios_login(ios_driver):
    driver = ios_driver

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

    products_title = driver.find_element(AppiumBy.XPATH, "//*[@label='PRODUCTS']")
    assert products_title.text == "PRODUCTS"
    
    take_screenshot(driver, "5. Products Page - Login Successful")
