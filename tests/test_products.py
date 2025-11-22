import pytest
from pages.producten_page import ProductenPage

@pytest.mark.usefixtures("setup")
class TestProducten:

    def test_fotocameras(self):
        pp = ProductenPage(self.driver, self.wait)
        pp.open_cameras()
