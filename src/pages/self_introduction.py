from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class SelfIntroduction(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'intro':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[6]/div[2]/a'),
        'gohome':(By.XPATH,'//*[@id="home"]')
    }
    def click_self_intro(self):
        self.intro.click()
    def click_gotohome(self):
        self.gohome.click()