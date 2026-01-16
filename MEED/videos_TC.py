from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
class AboutPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    MEEDURL = "https://www.youtube.com/watch?v=YQvlqWsnxCs&pp=ygUlaG93IHRvIGN1cnNvciBsb2NrIGluIHJvYmxveGluIHB5dGhvbg%3D%3D"
    linksDict = {
    }

    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()
    def test_AboutPage_TC(self):
        self.driver.get(self.MEEDURL)
        print("self.MEEDURL:", self.MEEDURL)

        #try:
        self.driver.get(self.MEEDURL)

        # Wait for the video to load
        time.sleep(5)  # Adjust this delay as needed

        # Find and click the play button
        play_button = self.driver.find_element(By.XPATH, "//div[@class='ytp-inline-preview-scrim']")
        play_button.click()

        # Wait for a few seconds (adjust as needed)
        time.sleep(4)

        #finally:
        print("The driver will close")
        # Close the browser window
        #self.driver.quit()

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




