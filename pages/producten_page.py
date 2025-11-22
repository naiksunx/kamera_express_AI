from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from .base_page import BasePage


class ProductenPage(BasePage):

    PRODUCTEN_TAB = (By.XPATH, '//a[@href="#Producten-tab"]')
    FOTO_TAB = (By.ID, "tst-products-mainlist-link1")
    SYSTEEMCAMERA = (By.ID, "systeemcamera")
    SONY_A7 = (By.XPATH, "//p[contains(text(),'Sony A7 IV body')]")
    ADD_TO_CART = (By.XPATH, "//button[@class='full-width sf-button']")

    def open_cameras(self):
        action = ActionChains(self.driver)

        self.hover(action, self.find(self.PRODUCTEN_TAB))
        self.hover(action, self.find(self.FOTO_TAB))

        self.click(self.SYSTEEMCAMERA)
        self.click(self.SONY_A7)
        self.click(self.ADD_TO_CART)

        self.driver.back()
        self.driver.back()
