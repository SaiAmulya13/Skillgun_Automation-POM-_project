from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class AttendedDrives(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'Attendeddrive':(By.ID,'ContentPlaceHolder1_ahrefattenddrive'),
        'home':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[4]/a')
    }
    def click_attended_drives(self):
        self.Attendeddrive.click()
    def click_hombtn(self):
        self.home.click()
