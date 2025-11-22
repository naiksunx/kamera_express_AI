import pytest
from pages.login_page import LoginPage

@pytest.mark.usefixtures("setup")
class TestLogin:

    def test_login(self):
        lp = LoginPage(self.driver, self.wait)
        lp.login("sunilrathodn999@gmail.com", "Naik@2025")
