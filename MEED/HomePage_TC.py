from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver

class HomePageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    MEEDURL = "https://mieedforall.wixsite.com/home"
    linksDict = {
    }

    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()
    def test_HomePage_TC(self):
        self.chromedriver.get(self.MEEDURL)
        print("self.MEEDURL:", self.MEEDURL)
        homeMenu = self.chromedriver.find_element(By.XPATH, "//span[normalize-space()='Home']").click()
        time.sleep(3)
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        for mylink in hyperLinkList:
            myHrefvalue = mylink.get_attribute("href");
            print("clicking on hyperlink", mylink.text, myHrefvalue)

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        # print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        #self.chromedriver.close()
        #self.chromedriver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)




