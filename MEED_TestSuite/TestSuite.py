import os
import time
import unittest
from datetime import datetime
from HTMLTestRunner.HTMLTestRunner import HTMLTestRunner
from MEED.LoginPage_TC import loginPageTest
from MEED.SignUPPage_TC import SignupPageTest
from MEED.HomePage_TC import HomePageTest
from MEED.AboutPage_TC import AboutPageTest
from MEED.ContactUs_TC import ContactUsPageTest
from MEED.SummerRearch_TC import SummerPageTest
from MEED.SummerRecording_TC import SummerRecordingPageTest
#from Utilis.SendEmail import MeRegSendEmail
#from Utilis.ZipFile import ZipFile
#from Utilis import CommonDriver
from Utilis.CommonDriver import CommonDriver
from Utilis.CommonUtilis import CommonUtils

dir = os.getcwd()
print("CurrentDirectory:" + dir)
CommonUtils.removeFiles("../Reports/", ".html")
CommonUtils.removeFiles("../Reports/images", ".png")
CommonUtils.removeFiles(".",  ".zip")
listOfBrowser = ["EDGE"]
#listOfBrowser = ["EDGE","FIREFOX", "CHROME"]

for browser in listOfBrowser:
    CommonDriver.browserName = browser

    MEEDLogin_Tcs = unittest.TestLoader().loadTestsFromTestCase(loginPageTest)
    MEEDSignUPPage_Tcs = unittest.TestLoader().loadTestsFromTestCase(SignupPageTest)
    MEEDHomePage_Tcs = unittest.TestLoader().loadTestsFromTestCase(HomePageTest)
    MEEDAboutPage_Tcs = unittest.TestLoader().loadTestsFromTestCase(AboutPageTest)
    MEEDContactUsPage_Tcs = unittest.TestLoader().loadTestsFromTestCase(ContactUsPageTest)
    MEEDSummerPage_Tcs = unittest.TestLoader().loadTestsFromTestCase(SummerPageTest)
    MEEDSummerRecordingPageTest_Tcs = unittest.TestLoader().loadTestsFromTestCase(SummerRecordingPageTest)
    #MEEDLogin_Tcs = unittest.TestLoader().loadTestsFromTestCase(loginPageTest)


    sanityTestSuite = unittest.TestSuite(
        [MEEDLogin_Tcs,MEEDSignUPPage_Tcs,MEEDHomePage_Tcs,MEEDAboutPage_Tcs,MEEDContactUsPage_Tcs,
         MEEDSummerPage_Tcs,MEEDSummerRecordingPageTest_Tcs])
    functionalTestSuite = unittest.TestSuite(
        [])
    masterTestSuite = unittest.TestSuite(
        [MEEDLogin_Tcs])

    print("CommonDriver().browserName :", CommonDriver.browserName)
    today = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    print("The Report Date:", today)
    # open the report file
    outfile = open(dir + "\\..\\Reports\\Meed_SanityTestSuit_Report_" + browser + "_" + today + ".html", "w")

    runner = HTMLTestRunner(stream=outfile, title='Meed SanityTestSuit Report', description='Acceptance Tests')
    # runner = HTMLTestRunner.HTMLTestRunner(stream=outfile, title='Mereg SanityTestSuit Report', description='Acceptance Tests')

    # run the suite
    runner.run(masterTestSuite)
    #runner.run(masterTestSuite)
    #runner.run(masterTestSuite)
    outfile.close()
# only uncomment it is required send mail
'''
ZipFile().createZipFile()
print("Zip file is created")
time.sleep(30)
yahooObj = MeRegSendEmail()
yahooObj.test_sendYahooMail()
'''