from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class ScheduleDriveTest(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'scheduldriv':(By.ID,'ContentPlaceHolder1_a3'),
    }
    def click_sdt(self):
        self.scheduldriv.click()
