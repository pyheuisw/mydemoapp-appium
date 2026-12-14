from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class CartPage(BasePage):
   
   # 지수님이 Inspector로 직접 찾은 로케이터 8개
   FIRST_PRODUCT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productIV")
   ADD_TO_CART_BTN = (AppiumBy.ACCESSIBILITY_ID, "Tap to add product to cart")
   CART_ICON = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartIV")
   PLUS_BTN = (AppiumBy.ACCESSIBILITY_ID, "Increase item quantity")
   QTY_TEXT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noTV")
   TOTAL_PRICE_TEXT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/totalPriceTV")
   REMOVE_BTN = (AppiumBy.ACCESSIBILITY_ID, "Removes product from cart")
   EMPTY_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noItemTitleTV")
   PROCEED_BTN = (AppiumBy.ACCESSIBILITY_ID, "Confirms products for checkout")

   def add_first_product_to_cart(self):
       self.click(self.FIRST_PRODUCT)
       self.click(self.ADD_TO_CART_BTN)
       self.click(self.CART_ICON)

   def increase_quantity(self):
       self.click(self.PLUS_BTN)

   def get_quantity(self):
       return self.get_text(self.QTY_TEXT)
   
   def get_total_price(self):
       return self.get_text(self.TOTAL_PRICE_TEXT)
   
   def remove_item(self):
       self.click(self.REMOVE_BTN)

   def get_empty_title(self):
       return self.get_text(self.EMPTY_TITLE)

   def proceed_to_checkout(self):
       self.click(self.PROCEED_BTN)