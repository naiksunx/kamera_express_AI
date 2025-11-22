from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from .base_page import BasePage


class MerkenPage(BasePage):
    MERKEN_TAB = (By.XPATH, '//a[@href="#Merken-tab"]')
    CANON_TAB = (By.XPATH, '//a[@href="#canon"]')

    CANON_SYSTEEMCAMERA = (By.XPATH, '//a[@href="canon-systeemcamera"]')
    CANON_PRODUCT = (By.XPATH, "//p[contains(text(),'Canon EOS R6 mark II body')]")
    ADD_TO_CART = (By.XPATH, "//button[@class='full-width sf-button']//div")

    def canon(self):
        action = ActionChains(self.driver)

        self.hover(action, self.find(self.MERKEN_TAB))
        self.hover(action, self.find(self.CANON_TAB))

        self.click(self.CANON_SYSTEEMCAMERA)
        self.click(self.CANON_PRODUCT)
        self.click(self.ADD_TO_CART)

        self.driver.back()
        self.driver.back()
