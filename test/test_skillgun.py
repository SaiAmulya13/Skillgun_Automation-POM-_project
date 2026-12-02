from selenium import webdriver
import time

from src.pages.referafriend import ReferFriend
from src.pages.scheduledrives import ScheduleDriveTest
from src.pages.skillgunmain import SkillgunMain
from src.pages.newplacementdriveapply import Newplacement
#from src.pages.gohome import GoHome
from src.pages.profilesettings import ProfileSettings
from src.pages.editeducationdetails import EditEducationDetails
from src.pages.editcontactdetails import EditContactDetails
from src.pages.uploadresume import UpdateResume
from src.pages.inertviewschedules import InterviewSchedules
from src.pages.applieddrives import AppliedDrives
from src.pages.attendeddrives import AttendedDrives
from src.pages.coursematerials import CourseMaterials
from src.pages.mockinterview import MockInterview
from src.pages.scheduledrives import ScheduleDriveTest
from src.pages.self_introduction import SelfIntroduction
from src.pages.referafriend import ReferFriend
from src.pages.displayattendance import Attendance
driver=webdriver.Chrome()
def test_skillgun_login():
    driver.get('http://skillgun.com')
    s=SkillgunMain(driver)
    s.enter_mobile('7981506821')
    time.sleep(3)
    s.enter_email('saiamulya4347@gmail.com')
    s.enter_pwd('Amulya@4347')
    time.sleep(3)
    s.click_cb()
    time.sleep(10)
    #enter captcha Manually
    s.click_lg()
    time.sleep(5)
    assert 'Home' in driver.current_url
def test_newplacement():
    n=Newplacement(driver)
    n.click_newplacement()
    time.sleep(3)
    assert 'NewPlacementDrive' in driver.current_url
    time.sleep(5)
    driver.back()
    time.sleep(2)
# def test_go_home():
#     a=GoHome(driver)
#     a.gohome()
#     time.sleep(2)
#     assert 'Home' in driver.current_url
def test_pro_se():
    p=ProfileSettings(driver)
    p.click_ps()
    time.sleep(2)
    assert 'ProfileSetting' in driver.current_url
def test_editeducate():
    e=EditEducationDetails(driver)
    e.editeducate()
    time.sleep(5)
    assert 'EducationDetails' in driver.current_url
    driver.back()
def test_edit_contact():
    c=EditContactDetails(driver)
    c.edit_contact()
    time.sleep(5)
    c.click_whatsno()
    time.sleep(2)
    c.click_save()
    time.sleep(2)
    c.click_text1()
    time.sleep(2)
    assert 'EditContactDetails' in driver.current_url
    driver.back()
    driver.back()
def test_updateres():
    u=UpdateResume(driver)
    u.click_updateres1()
    time.sleep(4)
    u.click_browse1()
    time.sleep(10)
    u.click_upload1()
    time.sleep(7)
    assert 'UploadResume' in driver.current_url
    time.sleep(4)
    u.click_home()
    time.sleep(4)
def test_interview_schedules():
    i=InterviewSchedules(driver)
    i.interviewschedule()
    time.sleep(5)
    assert 'Interviews' in driver.current_url
    i.click_gotohome()
    assert 'Home' in driver.current_url
def test_applieddrive():
    ap=AppliedDrives(driver)
    ap.click_applieddrive()
    time.sleep(5)
    assert 'AppliedDrives' in driver.current_url
    ap.click_homebt()
    time.sleep(4)
def test_attendeddri():
    at=AttendedDrives(driver)
    at.click_attended_drives()
    time.sleep(10)
    assert 'AttendedDriveDetails' in driver.current_url
    at.click_hombtn()
    time.sleep(4)
def test_coursemate():
    cm=CourseMaterials(driver)
    cm.click_coursematerials()
    time.sleep(5)
    assert 'CourseMaterial' in driver.current_url
    time.sleep(3)
    driver.back()
def test_mockinter():
    mk=MockInterview(driver)
    mk.click_mock()
    time.sleep(4)
    assert 'MockInterviewTips' in driver.current_url
    mk.click_hombutn()
    time.sleep(3)
def test_scheduledrivetest():
    sd=ScheduleDriveTest(driver)
    sd.click_sdt()
    assert 'ScheduledDriveTests' in driver.current_url
    time.sleep(5)
    driver.back()
def test_selfintroduction():
    s=SelfIntroduction(driver)
    s.click_self_intro()
    assert 'SelfIntroduction' in driver.current_url
    time.sleep(4)
    s.click_gotohome()
    time.sleep(3)
def test_referafrnd():
    r=ReferFriend(driver)
    r.click_referfrnd()
    time.sleep(4)
    driver.back()
    time.sleep(2)
def test_attendance():
    da=Attendance(driver)
    da.click_attendance()
    time.sleep(4)
    assert 'DisplayStudentAttendance' in driver.current_url
    time.sleep(3)
    driver.back()
