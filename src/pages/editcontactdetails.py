from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class EditContactDetails(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'editcontact':(By.ID,"ContentPlaceHolder1_hlEditContact"),
        'whatsappno':(By.ID,'ContentPlaceHolder1_RadioButtonList1_0'),
        'savedetails':(By.ID,'ContentPlaceHolder1_btnSubmit'),
        'text':(By.ID,'ContentPlaceHolder1_pmsg')
    }
    def edit_contact(self):
        self.editcontact.click()
    def click_whatsno(self):
        self.whatsappno.click()
    def click_save(self):
        self.savedetails.click()
    def click_text1(self):
        self.text.click()