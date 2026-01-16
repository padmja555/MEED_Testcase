import random
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from selenium.webdriver.support.wait import WebDriverWait

from Utilis.CommonDriver import CommonDriver
class AboutPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    MEEDURL = "https://mieedforall.wixsite.com/home"
    linksDict = {
    }

    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()


    def test_MEED_Summer_Submenu_TC(self):
        self.driver.get(self.MEEDURL)
        element=self.driver.find_element(By.XPATH, "//span[normalize-space()='Summer Research']")
                                               #"//p[text()='Academics']")
        actions=ActionChains(self.driver)
        actions.move_to_element(element)
        actions.perform()
        print('acadamics.innerHTML:', element.get_attribute("href"))
    def test_MEED_summerrearch_Submenu1_TC(self):
        print('Entered inside test_MEED_Academics_Submenu_TC:')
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
        time.sleep(10)
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(summer_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')
        time.sleep(6)
        self.driver.find_element(By.XPATH, "//*[@id='comp-ksfi7yww1']/a").click()
        time.sleep(6)

       #try:
        '''
        ###Just Pay videos####
        self.driver.get("https://youtu.be/Klf-5sC7LGs")

        # Wait for the video to load
        time.sleep(5)  # Adjust this delay as needed

        # Find and click the play button
        play_button =self.driver.find_element(By.XPATH, "//*[@id='ovie_playe']/div[4]/div")
        play_button.click()
        '''
        # Wait for a few seconds (adjust as needed)
        time.sleep(8)
        reelements=self.driver.find_elements(By.XPATH, "//*[@id='player']")
                                             #"//div[@id='player']")
                                             #"//div[@class='ytp-cued-thumbnail-overlay']")
        print("list of Recordings:", len(reelements))
        reeoptIndex = random.randrange(0, len(reelements))
        print("optIndex:", reeoptIndex)
        reelements[reeoptIndex].click()

    #inally:
   #self.driver.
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