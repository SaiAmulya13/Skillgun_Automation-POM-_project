from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class InterviewSchedules(PageFactory):
    def __init__(self,driver):
        self.driver=driver
    locators={
        'interview':(By.ID,"ContentPlaceHolder1_ahrefInterview"),
        'home':(By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[2]/fieldset/div[4]/a')
    }
    def interviewschedule(self):
        self.interview.click()
    def click_gotohome(self):
        self.home.click()