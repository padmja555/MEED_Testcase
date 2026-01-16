from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from selenium.webdriver.support.wait import WebDriverWait
from Utilis.CommonDriver import CommonDriver

class SummerRecordingPageTest(unittest.TestCase):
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

    def test_MEED_summerrearch_Recording_TC(self):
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

       #***************************************************************************
        time.sleep(3)
        '''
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
        '''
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
        print('***********************Recording UI/UX Desgin is complete **************')
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        actions=ActionChains(self.driver)
        actions.move_to_element(summer_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')
        time.sleep(10)
        self.driver.find_element(By.XPATH, "//*[@id='comp-kqvvyspp']/a/div/span[1]").click()

        print('***********************Web Technology is complete **************')
        time.sleep(3)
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
        time.sleep(10)
        self.driver.find_element(By.XPATH, "//*[@id='comp-kqvw0mky2']/a/div").click()
        print('***********************Recording Python is click complete **************')
        time.sleep(3)
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(summer_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//*[@id='comp-komqs3lw']/nav/ul/li[2]/div/div/div/ul/li[3]/a/div/span"))
                                                                          #,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')
        time.sleep(10)
        self.driver.find_element(By.XPATH, "//*[@id='comp-kqvw24g5']/a").click()
        print('***********************Recording Science Fair Boot Camp is click complete **************')
        time.sleep(6)
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(summer_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//*[@id='comp-komqs3lw']/nav/ul/li[2]/div/div/div/ul/li[3]/a/div/span"))
                                                                          #,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')
        time.sleep(10)
        self.driver.find_element(By.XPATH, "//*[@id='comp-krzqqbs6']/a/div/span[1]").click()
        print('***********************Recording Python-2 is click complete **************')
        time.sleep(6)
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(summer_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//*[@id='comp-komqs3lw']/nav/ul/li[2]/div/div/div/ul/li[3]/a/div/span"))
                                                                          #,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')
        time.sleep(10)
        self.driver.find_element(By.XPATH, "//*[@id='comp-kr1nykbh']/a/div/span[1]").click()
        print('***********************Recording Mobile App Game Development is click complete **************')
        time.sleep(6)
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(summer_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//*[@id='comp-komqs3lw']/nav/ul/li[2]/div/div/div/ul/li[3]/a/div/span"))
                                                                          #,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')
        time.sleep(10)
        self.driver.find_element(By.XPATH, "//*[@id='comp-kqvw0zeb3']/a/div/span[1]").click()
        print('***********************Recording Math Olympiad Boot Camp is click complete **************')
        time.sleep(6)
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(summer_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//*[@id='comp-komqs3lw']/nav/ul/li[2]/div/div/div/ul/li[3]/a/div/span"))
                                                                          #,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')
        time.sleep(10)
        self.driver.find_element(By.XPATH, "//*[@id='comp-krzqsqts']/a/div/span[1]").click()
        print('***********************Recording Science Olympiad Boot Camp is click complete **************')
        time.sleep(6)
        summer_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//nav/ul/li[2]/a/div/span"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(summer_Locator)
        actions.perform()
        summer_Recording=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//*[@id='comp-komqs3lw']/nav/ul/li[2]/div/div/div/ul/li[3]/a/div/span"))
                                                                          #,"//span[normalize-space()='Recordings']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        summer_Recording.click()
        print('***********************Recording click is complete **************')
        time.sleep(10)
        self.driver.find_element(By.XPATH, "//*[@id='comp-kr1o0eyq']/a/div/span[1]").click()
        print('***********************Recording Angular is click complete **************')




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




