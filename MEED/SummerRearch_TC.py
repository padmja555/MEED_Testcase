from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time

from selenium.webdriver.support.wait import WebDriverWait

from Utilis.CommonDriver import CommonDriver

class SummerPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    MEEDURL = "https://mieedforall.wixsite.com/home"
    linksDict = {
    }

    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()

    def test_MEED_Summerrearch_Submenu_TC(self):
        self.driver.get(self.MEEDURL)
        element=self.driver.find_element(By.XPATH, "//span[normalize-space()='Summer Research']")
                                               #"//p[text()='Academics']")
        actions=ActionChains(self.driver)
        actions.move_to_element(element)
        actions.perform()
        print('acadamics.innerHTML:', element.get_attribute("href"))
    def test_summerrearch_Submenus_TC(self):
        print('Entered inside test_IASPA_Academics_Submenu_TC:')
        self.driver.get(self.MEEDURL)
        time.sleep(3)
        #acadamics_Locator = self.driver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a")
        time.sleep(3)
        Summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(Summer_Locator)
        actions.perform()

        print('***********************SummerRearch click is complete **************' )
        #*******************************************************************************

        time.sleep(5)
        acadamics_Locator = WebDriverWait(self.driver, 10). \
            until(lambda driver: self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        # print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions = ActionChains(self.driver)
        actions.move_to_element(Summer_Locator)
        actions.perform()

        summer_EventsElement = WebDriverWait(self.driver, 10). \
            until(lambda driver: self.driver.find_element(By.XPATH,"//nav/ul/li[2]/div/div/div/ul/li[1]/a"))
                                                          #"//a[@class='itemDepth12472627565__root itemDepth12472627565--isHovered submenu815198092__menuItem']//div[@class='itemDepth12472627565__container']"))
        summer_EventsElement.click()
        print('***********************Events click is complete **************')

        #***************************************************************************
        time.sleep(3)
        acadamics_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(Summer_Locator)
        actions.perform()

        summer_AnnoucementElement=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//span[normalize-space()='Announcements']"))
        summer_AnnoucementElement.click()
        print('***********************Annoucement click is complete **************')
        time.sleep(10)
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')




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




