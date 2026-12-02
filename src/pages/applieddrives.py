from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class AppliedDrives(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'applieddriv':(By.ID,'ContentPlaceHolder1_ahrefapplieddrive'),
        'home':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div[1]/fieldset/div[2]/a')
    }
    def click_applieddrive(self):
        self.applieddriv.click()
    def click_homebt(self):
        self.home.click()