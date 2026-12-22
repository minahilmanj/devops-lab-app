import json, os, time, urllib.request
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

URL = os.environ.get("APP_URL", "http://localhost:8080")

def browser():
    options = webdriver.ChromeOptions()
    if os.environ.get("CI"):
        options.add_argument("--headless=new")
    d = webdriver.Chrome(options=options)
    d.get(URL)
    return d

def add_note(d, text):
    d.find_element(By.ID, "note").send_keys(text)
    d.find_element(By.ID, "add").click()
    WebDriverWait(d, 10).until(lambda d: text in d.find_element(By.ID, "notes").text)

def test_homepage_loads():
    d = browser()
    assert d.find_element(By.ID, "title").text == "DevOps Notes App"
    d.quit()

def test_add_note():
    d = browser()
    add_note(d, f"selenium {time.time()}")
    d.quit()

def test_api_returns_note():
    d = browser()
    text = f"api {time.time()}"
    add_note(d, text)
    data = json.load(urllib.request.urlopen(URL + "/api/notes"))
    assert any(n["text"] == text for n in data)
    d.quit()
