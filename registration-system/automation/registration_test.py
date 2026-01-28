import time
import os

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

print("Automation script started...")

# ===============================
# PATH SETUP
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")

if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

# ===============================
# CHROME SETUP
# ===============================
options = Options()
options.add_argument("--start-maximized")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

# ===============================
# OPEN APPLICATION
# ===============================
index_path = os.path.abspath(os.path.join(BASE_DIR, "..", "index.html"))
driver.get("file:///" + index_path)

print("Page opened")
print("Title:", driver.title)

wait = WebDriverWait(driver, 10)
time.sleep(2)

# ==================================================
# FLOW A: NEGATIVE TEST (Last Name Empty)
# ==================================================
driver.find_element(By.ID, "firstName").send_keys("John")
driver.find_element(By.ID, "email").send_keys("john@test.com")
driver.find_element(By.ID, "phone").send_keys("9876543210")
driver.find_element(By.ID, "password").send_keys("Test@123")
driver.find_element(By.ID, "confirmPassword").send_keys("Test@123")
driver.find_element(By.ID, "terms").click()

error_text = wait.until(
    EC.visibility_of_element_located((By.ID, "lastNameError"))
).text

assert error_text == "Last name required"

driver.save_screenshot(os.path.join(SCREENSHOT_DIR, "error-state.png"))
print("❌ Negative test passed")

driver.refresh()
time.sleep(2)

# ==================================================
# FLOW B: POSITIVE TEST (All Valid Data)
# ==================================================
driver.find_element(By.ID, "firstName").send_keys("John")
driver.find_element(By.ID, "lastName").send_keys("Doe")
driver.find_element(By.ID, "email").send_keys("john.doe@test.com")
driver.find_element(By.ID, "phone").send_keys("9876543210")

driver.find_element(By.ID, "country").send_keys("India")
time.sleep(1)
driver.find_element(By.ID, "state").send_keys("Telangana")
time.sleep(1)
driver.find_element(By.ID, "city").send_keys("Hyderabad")

# SELECT GENDER (MANDATORY)
driver.find_element(By.XPATH, "//input[@value='Male']").click()

driver.find_element(By.ID, "password").send_keys("Test@123")
driver.find_element(By.ID, "confirmPassword").send_keys("Test@123")
driver.find_element(By.ID, "terms").click()

# Wait until submit enabled and click
wait.until(EC.element_to_be_clickable((By.ID, "submitBtn")))
driver.find_element(By.ID, "submitBtn").click()

# Wait for success message
success_msg = wait.until(
    EC.visibility_of_element_located((By.ID, "successMessage"))
).text

assert "Registration Successful" in success_msg

driver.save_screenshot(os.path.join(SCREENSHOT_DIR, "success-state.png"))
print("✅ Positive test passed")

# ==================================================
# FLOW C: LOGIC VALIDATION (Password Mismatch)
# ==================================================
driver.refresh()
time.sleep(2)

driver.find_element(By.ID, "country").send_keys("USA")
time.sleep(1)
driver.find_element(By.ID, "state").send_keys("Texas")
time.sleep(1)
driver.find_element(By.ID, "city").send_keys("Dallas")

driver.find_element(By.ID, "password").send_keys("Test@123")
driver.find_element(By.ID, "confirmPassword").send_keys("Wrong123")

pwd_error = wait.until(
    EC.visibility_of_element_located((By.ID, "confirmPasswordError"))
).text

assert pwd_error == "Passwords do not match"

driver.save_screenshot(os.path.join(SCREENSHOT_DIR, "logic-validation.png"))
print("🔁 Logic validation passed")

time.sleep(2)
driver.quit()

print("Automation completed successfully")
