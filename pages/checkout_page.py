from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class CheckoutPage(BasePage):
   # 지수님이 찾은 배송지 로케이터
   FULL_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameET")
   ADDRESS1 = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ET")
   CITY = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityET")
   ZIP = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/zipET")
   COUNTRY = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryET")
   TO_PAYMENT_BTN = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")
   # 카드 결제 로케이터
   CARD_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
   CARD_NUMBER = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
   EXP_DATE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateET")
   SECURITY_CODE = (
       AppiumBy.ID,
       "com.saucelabs.mydemoapp.android:id/securityCodeET",
   )
   REVIEW_ORDER_BTN = (
       AppiumBy.ID,
       "com.saucelabs.mydemoapp.android:id/paymentBtn",
   )
   # 주문 확인 & 완료 로케이터
   PLACE_ORDER_BTN = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")
   COMPLETE_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/completeTV")
   def fill_shipping_address(self, name, address, city, zip_code, country):
       self.type_text(self.FULL_NAME, name)
       self.type_text(self.ADDRESS1, address)
       self.type_text(self.CITY, city)
       self.type_text(self.ZIP, zip_code)
       self.type_text(self.COUNTRY, country)
       self.click(self.TO_PAYMENT_BTN)
   def fill_payment_info(self, name, card_num, exp, cvv):
       self.type_text(self.CARD_NAME, name)
       self.type_text(self.CARD_NUMBER, card_num)
       self.type_text(self.EXP_DATE, exp)
       self.type_text(self.SECURITY_CODE, cvv)
       self.click(self.REVIEW_ORDER_BTN)
   def place_order(self):
       self.click(self.PLACE_ORDER_BTN)
   def get_complete_title(self):
       return self.get_text(self.COMPLETE_TITLE)