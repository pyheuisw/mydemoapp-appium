import allure
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

@pytest.fixture
def driver(request):
   options = UiAutomator2Options()
   options.platform_name = "Android"
   options.automation_name = "UiAutomator2"
   options.app_package = "com.saucelabs.mydemoapp.android"
   options.app_activity = ".view.activities.SplashActivity"
   options.app_wait_activity = "*"
   driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
   yield driver
   # 테스트가 실패하면 자동으로 화면 캡처해서 Allure에 붙이기
   if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
       allure.attach(
           driver.get_screenshot_as_png(),
           name="failure_screenshot",
           attachment_type=allure.attachment_type.PNG,
       )
   driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
   outcome = yield
   rep = outcome.get_result()
   setattr(item, "rep_" + rep.when, rep)