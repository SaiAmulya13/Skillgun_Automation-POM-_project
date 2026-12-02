from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class UpdateResume(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'update_resume':(By.ID,'ContentPlaceHolder1_hlUploadResume'),
        'browse':(By.ID,'ContentPlaceHolder1_btnBrowse'),
        'upload':(By.ID,'ContentPlaceHolder1_btnUpload'),
        'home':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div[2]/div[2]/a')
    }
    def click_updateres1(self):
        self.update_resume.click()
    def click_browse1(self):
        self.browse.click()
    def click_upload1(self):
        self.upload.click()
    def click_home(self):
        self.home.click()

