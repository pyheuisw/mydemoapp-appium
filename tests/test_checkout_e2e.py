import allure
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage

@allure.feature("결제 E2E")
@allure.title("상품 담기부터 배송지·카드 결제 후 주문 완료까지 E2E 검증")
def test_full_checkout_e2e(driver):
   cart_page = CartPage(driver)
   login_page = LoginPage(driver)
   checkout_page = CheckoutPage(driver)
   with allure.step("1. 첫 번째 상품 장바구니 담고 주문하기 클릭"):
       cart_page.add_first_product_to_cart()
       cart_page.proceed_to_checkout()
   with allure.step("2. 주문 전 로그인 (bob@example.com)"):
       login_page.login("bob@example.com", "10203040")
   with allure.step("3. 배송지 정보 입력"):
       checkout_page.fill_shipping_address(
           name="Jisoo Jeong",
           address="Teheran-ro 123",
           city="Seoul",
           zip_code="06234",
           country="Republic of Korea",
       )
   with allure.step("4. 카드 결제 정보 입력"):
       checkout_page.fill_payment_info(
           name="Jisoo Jeong",
           card_num="325812657568789",
           exp="03/28",
           cvv="123",
       )
   with allure.step("5. 주문하기 클릭 및 완료 화면(Checkout Complete) 검증"):
       checkout_page.place_order()
       complete_msg = checkout_page.get_complete_title()
       assert "complete" in complete_msg.lower()