from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

def get_price_dell(url):

    service = Service(ChromeDriverManager().install())
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")

    driver = webdriver.Chrome(service=service, options=options)
    driver.get(url)

    soup = BeautifulSoup(driver.page_source, 'html.parser')
    cost = soup.find("div", class_="smart-popover-btn").getText().strip()
    return cost

print(get_price_dell("https://www.dell.com/en-sg/shop/alienware-27-360hz-qd-oled-gaming-monitor-aw2725df/apd/210-blqh/monitors-monitor-accessories"))
