import time

from selenium import webdriver
from selenium.common import WebDriverException
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.edge.options import Options
from pages.population_page import PopulationPage


def test_population():
    options = Options()
    #options.add_argument("--headless=new")
    options.add_argument("--disable_gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Edge(options=options)
    driver.get("https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live")
    pop_page = PopulationPage(driver)

    print("\n Press CTRL+C to quit")
    try:
        while True:
            try:
                population= pop_page.get_population()
                print("Current population is ",population)
            except WebDriverException as e:
                print("error in fetching population",e)
                break
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\n stopped by user")
    finally:
        driver.quit()



























