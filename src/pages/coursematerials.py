from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class CourseMaterials(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'coursemat':(By.ID,'a1'),
    }
    def click_coursematerials(self):
        self.coursemat.click()
