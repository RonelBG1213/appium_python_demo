import pytest
import base64
from pytest_html import extras
from pathlib import Path
from datetime import datetime
import re


manual_screenshots = []
screenshot_dir = Path(__file__).parent / 'reports' / 'screenshots'


def pytest_configure(config):
    reports_dir = Path(__file__).parent / 'reports'
    reports_dir.mkdir(parents=True, exist_ok=True)


def take_screenshot(driver, description=""):
    try:
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        
        screenshot = driver.get_screenshot_as_png()
        encoded_screenshot = base64.b64encode(screenshot).decode('utf-8')
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
        safe_desc = re.sub(r'[^\w\s-]', '', description).strip().replace(' ', '_')
        filename = f"{timestamp}_{safe_desc}.png"
        filepath = screenshot_dir / filename
        
        with open(filepath, 'wb') as f:
            f.write(screenshot)
        
        manual_screenshots.append({
            'screenshot': encoded_screenshot,
            'description': description,
            'filepath': str(filepath)
        })
        
        print(f"Screenshot saved: {filepath}")
        
    except Exception as e:
        print(f"Failed to capture manual screenshot: {e}")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    global manual_screenshots
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extras', [])

    if report.when == 'call':
        if manual_screenshots:
            for idx, shot in enumerate(manual_screenshots, 1):
                desc = shot['description'] if shot['description'] else f"Screenshot {idx}"
                filepath = shot.get('filepath', 'N/A')
                extra.append(extras.html(
                    f'<div class="screenshot">'
                    f'<h4 style="margin:10px 0 5px 0;color:#333;">{desc}</h4>'
                    f'<p style="margin:5px 0;color:#666;font-size:12px;">Saved: {filepath}</p>'
                    f'<img src="data:image/png;base64,{shot["screenshot"]}" '
                    f'style="width:600px;height:auto;border:2px solid #ddd;margin:10px 0;"/>'
                    f'</div>'
                ))
        
        driver = getattr(item, 'driver', None)
        
        if driver:
            try:
                screenshot_dir.mkdir(parents=True, exist_ok=True)
                
                screenshot = driver.get_screenshot_as_png()
                encoded_screenshot = base64.b64encode(screenshot).decode('utf-8')
                
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                filename = f"{timestamp}_Final_Screenshot.png"
                filepath = screenshot_dir / filename
                
                with open(filepath, 'wb') as f:
                    f.write(screenshot)
                
                extra.append(extras.html(
                    f'<div class="screenshot">'
                    f'<h4 style="margin:10px 0 5px 0;color:#333;">Final Screenshot (Test End)</h4>'
                    f'<p style="margin:5px 0;color:#666;font-size:12px;">Saved: {filepath}</p>'
                    f'<img src="data:image/png;base64,{encoded_screenshot}" '
                    f'style="width:600px;height:auto;border:2px solid #ddd;margin:10px 0;"/>'
                    f'</div>'
                ))
                
            except Exception as e:
                print(f"Failed to capture final screenshot: {e}")
        
        report.extras = extra
        manual_screenshots = []

