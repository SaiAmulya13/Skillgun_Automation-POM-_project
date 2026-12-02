from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class EditEducationDetails(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'editeducation':(By.ID,"ContentPlaceHolder1_hlEditEducational")
    }
    def editeducate(self):
        self.editeducation.click()