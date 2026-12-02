from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class ProfileSettings(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'ps':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[4]/div[3]/a')
    }
    def click_ps(self):
        self.ps.click()