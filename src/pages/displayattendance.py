from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class Attendance(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'displayattendance':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[7]/div[1]/a')
    }
    def click_attendance(self):
        self.displayattendance.click()