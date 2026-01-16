from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver

class ContactUsPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    MEEDURL = "https://mieedforall.wixsite.com/home"
    linksDict = {
    }

    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()
    def test_ContactUsPage_TC(self):
        self.driver.get(self.MEEDURL)
        print("self.MEEDURL:", self.MEEDURL)
        homeMenu = self.driver.find_element(By.XPATH, "//span[normalize-space()='Contact Us']").click()
        time.sleep(3)
        hyperLinkList = self.driver.find_elements(By.XPATH, "//a[@href]")
        for mylink in hyperLinkList:
            myHrefvalue = mylink.get_attribute("href");
            print("clicking on hyperlink", mylink.text, myHrefvalue)

    def test_Contact1Page_TC(self):
        self.driver.get(self.MEEDURL)
        print("self.MEEDURL:", self.MEEDURL)
        homeMenu = self.driver.find_element(By.XPATH, "//span[normalize-space()='Contact Us']").click()
        time.sleep(3)
        result = self.driver.find_element(By.XPATH, "//*[@id='comp-knskyiu3']/h2")
                                          #"//span[contains(text(),'MIEED')]]")
        print("Result value:" + result.text)
        if (result.text == "MIEED"):
            #print("\n Inside if:" + result.text)
            print("Login into MIEED")
            self.assertTrue("Sucessfuly Login into MIEED Account page ", True)
        else:
            print("\n Inside else:" + result.text)
            self.assertFalse("Failed to  Login into MIEED ", False)
            #self.assertTrue("Failed to  Login into IASPA Workspace ", False)


    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        # print(screenShotName + ",Name:" + self._testMethodName)
        self.driver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        #self.driver.close()
        #self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)




