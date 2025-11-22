from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def hover(self, action, element):
        action.move_to_element(element).perform()
