from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class EditContactDetails(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'editcontact':(By.ID,"ContentPlaceHolder1_hlEditContact")
    }
    def edit_contact(self):
        self.editcontact.click()