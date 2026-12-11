import allure
import pytest
from pages.login_page import LoginPage

@allure.feature("로그인")
@allure.title("로그인 예외 케이스 검증: {expected_error}")
@pytest.mark.parametrize(
   "username, password, expected_error",
   [
       ("", "", "Username is required"),
       ("alice@example.com", "", "Enter Password"),
       ("alice@example.com", "10203040", "Sorry this user has been locked out"),
   ],
)
def test_login_negative_cases(driver, username, password, expected_error):
   login_page = LoginPage(driver)
   with allure.step("로그인 화면 열기"):
       login_page.open_login_screen()
   with allure.step(f"로그인 시도 (아이디: '{username}')"):
       login_page.login(username, password)
   with allure.step(f"에러 문구 '{expected_error}' 확인"):
       assert expected_error in login_page.get_error_text(expected_error)