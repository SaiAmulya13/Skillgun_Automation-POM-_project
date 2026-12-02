from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class ReferFriend(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'refer':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[3]/div[1]/a')
    }
    def click_referfrnd(self):
        self.refer.click()
