from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PopulationPage:
    def __init__(self,driver):
        self.driver = driver
        self.population_xpath="//h1[text()='World population']/ preceding-sibling::div[@class='counter-ticker is-size-2-mobile']"


    def get_population(self):
        element = WebDriverWait(self.driver,0.5).until(EC.presence_of_element_located((By.XPATH,self.population_xpath)))
        return element.text






    

