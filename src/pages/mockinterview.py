from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class MockInterview(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'mockint':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[5]/div[4]/a'),
        'hombtn':(By.XPATH,'//*[@id="home"]')
    }
    def click_mock(self):
        self.mockint.click()
    def click_hombutn(self):
        self.hombtn.click()