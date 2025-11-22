from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from .base_page import BasePage


class InspiratiePage(BasePage):

    INSPIRATIE_TAB = (By.XPATH, '//a[@href="#Inspiratie-tab"]')
    NATUUR_ITEM = (By.XPATH, '//a[@href="#natuurfotografie"]')
    LANDSCAPE = (By.XPATH, '(//a[@id="landschapsfotografie"])[2]')

    def natuurfotografie(self):
        action = ActionChains(self.driver)

        self.hover(action, self.find(self.INSPIRATIE_TAB))
        self.hover(action, self.find(self.NATUUR_ITEM))

        self.click(self.LANDSCAPE)
        self.driver.back()
