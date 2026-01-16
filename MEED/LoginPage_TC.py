from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver

class loginPageTest(unittest.TestCase):
    SCREENSHOT_PATH ='../Reports/images/'
    MEEDURL = "https://mieedforall.wixsite.com/home"
    linksDict = {
    }
    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()

    def test_MEED_More_Submenu_TC(self):
        self.driver.get(self.MEEDURL)
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[@class='YT_9QV']").click()
        time.sleep(5)
        self.driver.find_element(By.XPATH, "//button[contains(text(),'Log In')]").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH,
                                       "//span[normalize-space()='Log in with Google']").click()

        self.driver.find_element(By.XPATH,
                                       "//span[@class='M3I7Z2 wixui-button__label']").click()



    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.driver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        #self.driver.close()
        #self.driver.quit()
        print("Test Completed")
if __name__ == "__main__":
    unittest.main(verbosity=2)