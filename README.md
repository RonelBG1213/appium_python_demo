# Appium Python Mobile Testing Framework

A straightforward Appium-based mobile testing framework for iOS and Android applications using Python and pytest.

## Features

- ✅ **iOS & Android Support** - Test both platforms with unified framework
- 📸 **Screenshot Capture** - Automatic and manual screenshot capture during tests
- 📊 **HTML Reports** - Detailed test reports with embedded screenshots
- 🎯 **pytest Integration** - Using pytest markers for easy test organization
- 💾 **Screenshot Management** - Screenshots saved as files and embedded in reports

## Prerequisites

- Python 3.7+
- Appium Server 2.x
- iOS Simulator (for iOS testing)
- Android Emulator/Device (for Android testing)
- Xcode (for iOS testing on macOS)
- Android SDK (for Android testing)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd straight_forward_appium_python
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install Appium:
```bash
npm install -g appium
```

## Project Structure

```
straight_forward_appium_python/
├── apps/                          # Mobile app files
│   ├── Android.SauceLabs.Mobile.Sample.app.2.7.1.apk
│   └── iOS.Simulator.SauceLabs.Mobile.Sample.app.2.7.1.app/
├── tests/                         # Test files
│   ├── test_android_saucelabs.py
│   └── test_ios_saucelabs.py
├── reports/                       # Test reports (generated)
│   └── screenshots/              # Screenshot files (generated)
├── conftest.py                   # pytest configuration and fixtures
├── pytest.ini                    # pytest settings
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## Configuration

### pytest.ini
Test configuration is defined in `pytest.ini`:
- Test discovery patterns
- Markers for iOS and Android tests
- Warning filters

### conftest.py
Contains:
- Screenshot capture functionality
- pytest hooks for HTML report integration
- Global test fixtures

## Running Tests

### Start Appium Server
```bash
appium --address 127.0.0.1 --port 4723
```

### Run Android Tests
```bash
pytest -v -m "android" --html=reports/report_android.html --self-contained-html
```

### Run iOS Tests
```bash
pytest -v -m "ios" --html=reports/report_ios.html --self-contained-html
```

### Run All Tests
```bash
pytest -v --html=reports/report_all.html --self-contained-html
```

## Test Markers

Tests are organized using pytest markers:
- `@pytest.mark.android` - Android platform tests
- `@pytest.mark.ios` - iOS platform tests

## Screenshot Capture

### Automatic Screenshots
- Final screenshot is automatically captured at the end of each test
- Screenshots are embedded in HTML reports

### Manual Screenshots
Use the `take_screenshot()` function in your tests:
```python
from conftest import take_screenshot

def test_example(android_driver):
    driver = android_driver
    take_screenshot(driver, "Step 1: Login page")
    # ... test code ...
    take_screenshot(driver, "Step 2: After login")
```

Screenshots are:
- Saved to `reports/screenshots/` directory with timestamps
- Embedded in HTML reports with descriptions
- Named with format: `YYYYMMDD_HHMMSS_mmm_Description.png`

## HTML Reports

HTML reports include:
- Test execution results (pass/fail)
- Execution time and metadata
- All screenshots with descriptions
- File paths for saved screenshots
- Test warnings and errors

Reports are self-contained (all assets embedded) for easy sharing.

## Device Configuration

### Android
Update in `tests/test_android_saucelabs.py`:
```python
desired_caps = {
    'platformName': 'Android',
    'appium:platformVersion': '16.0',
    'appium:deviceName': 'Pixel 9aTest',
    'appium:automationName': 'UiAutomator2',
    # ... other capabilities
}
```

### iOS
Update in `tests/test_ios_saucelabs.py`:
```python
desired_caps = {
    'platformName': 'iOS',
    'appium:platformVersion': '18.6',
    'appium:deviceName': 'iPhone 16',
    'appium:automationName': 'XCUITest',
    # ... other capabilities
}
```

## Test Application

The framework uses the Sauce Labs Mobile Sample App:
- **Android**: `Android.SauceLabs.Mobile.Sample.app.2.7.1.apk`
- **iOS**: `iOS.Simulator.SauceLabs.Mobile.Sample.app.2.7.1.app`

Test credentials:
- Username: `standard_user`
- Password: `secret_sauce`

## Troubleshooting

### iOS Bundle ID Error
If you get bundle ID errors, verify the correct bundle ID:
```bash
plutil -p apps/iOS.Simulator.SauceLabs.Mobile.Sample.app.2.7.1.app/Info.plist | grep CFBundleIdentifier
```

### iOS Simulator SDK Version
Check available iOS simulators:
```bash
xcrun simctl list runtimes
xcrun simctl list devices available
```

### Appium Connection Issues
Ensure Appium server is running:
```bash
appium --address 127.0.0.1 --port 4723
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new features
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:
- Create an issue in the repository
- Check existing issues for solutions
- Review Appium documentation: https://appium.io/

## Additional Resources

- [Appium Documentation](https://appium.io/docs/en/)
- [pytest Documentation](https://docs.pytest.org/)
- [pytest-html Documentation](https://pytest-html.readthedocs.io/)


dito kakaiba