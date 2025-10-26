import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSdUCd3UWQ3VOgeg0ZzNeT-xzNawU8AJ7Xidml-w1vhfBcvBWQ/viewform"
CSV_FILE = "formData.csv"

chrome_options = Options()

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

data = pd.read_csv(CSV_FILE)

for index, row in data.iterrows():
    print(f"\nSubmitting form for: {row['Full Name']}")
    driver.get(FORM_URL)
    time.sleep(3)

    text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
    textareas = driver.find_elements(By.CSS_SELECTOR, "textarea")
    date_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='date']")

    try:
        text_inputs[0].send_keys(row['Full Name'])
        text_inputs[1].send_keys(str(row['Contact Number']))
        text_inputs[2].send_keys(row['Email Id'])
        textareas[0].send_keys(row['Full Address'])
        text_inputs[3].send_keys(str(row['Pincode']))
        date_inputs[0].send_keys(str(row['Date of Birth']))
        text_inputs[4].send_keys(row['Gender'])
    except Exception as e:
        print(" Error while filling fields:", e)
        continue

    try:
        code_element = driver.find_element(By.CSS_SELECTOR, ".M7eMe b")
        verification_code = code_element.text.strip()
        print(f"Detected Verification Code: {verification_code}")

        verify_input = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")[-1]
        verify_input.send_keys(verification_code)
    except Exception as e:
        print(" Error while entering verification code:", e)
        continue

    try:
        submit_button = driver.find_element(By.CSS_SELECTOR, "div[role='button']")
        submit_button.click()
        time.sleep(10)
        print(" Form submitted successfully!")
    except Exception as e:
        print(" Error while submitting form:", e)

    time.sleep(3)

driver.quit()
print("\n All form submissions completed!")
