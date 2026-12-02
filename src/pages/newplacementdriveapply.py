from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class Newplacement(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'newplacementdrive':(By.ID,"ContentPlaceHolder1_ahrefnewdrive"),
    }
    def click_newplacement(self):
        self.newplacementdrive.click()
