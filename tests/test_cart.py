import allure
from pages.cart_page import CartPage

def parse_price(price_text):
   # "$ 29.99" 같은 글자에서 "$"와 공백을 빼고 숫자(29.99)로 바꿈
   return float(price_text.replace("$", "").strip())

@allure.feature("장바구니")
@allure.title("장바구니 수량 증가 시 금액 2배 및 삭제 후 빈 화면 검증")
def test_cart_quantity_and_remove(driver):
   cart_page = CartPage(driver)
   with allure.step("1. 첫 번째 상품 장바구니에 담고 장바구니 열기"):
       cart_page.add_first_product_to_cart()
       qty_one = cart_page.get_quantity()
       price_one = parse_price(cart_page.get_total_price())
       assert qty_one == "1"
   with allure.step("2. 수량 + 눌러서 2개 만들고 총금액 2배인지 확인"):
       cart_page.increase_quantity()
       qty_two = cart_page.get_quantity()
       price_two = parse_price(cart_page.get_total_price())
       assert qty_two == "2"
       assert price_two == round(price_one * 2, 2)
   with allure.step("3. Remove Item 눌러서 빈 장바구니 확인"):
       cart_page.remove_item()
       assert "no items" in cart_page.get_empty_title().lower()