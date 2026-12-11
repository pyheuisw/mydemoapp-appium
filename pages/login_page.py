from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class LoginPage(BasePage):
   MENU_BTN = (AppiumBy.ACCESSIBILITY_ID, "View menu")
   LOGIN_MENU_ITEM = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Log In")')
   USERNAME_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
   PASSWORD_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
   LOGIN_BTN = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/loginBtn")
   def open_login_screen(self):
       self.click(self.MENU_BTN)
       self.click(self.LOGIN_MENU_ITEM)
   def login(self, username, password):
       if username:
           self.type_text(self.USERNAME_INPUT, username)
       if password:
           self.type_text(self.PASSWORD_INPUT, password)
       self.click(self.LOGIN_BTN)
   def get_error_text(self, expected_text):
       error_locator = (
           AppiumBy.ANDROID_UIAUTOMATOR,
           f'new UiSelector().textContains("{expected_text}")',
       )
       return self.get_text(error_locator)