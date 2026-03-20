
#Swipe up on the screen
def swipe_up(driver):
    driver.execute_script("mobile: swipe", {
        "velocity": 700,
        "direction": "up"
    })
#Swipe down on the screen
def swipe_down(driver):
    driver.execute_script("mobile: swipe", {
        "velocity": 700,
        "direction": "down"
    })
#Set Dark mode on the mobile
def set_dark_mode(driver):
    driver.execute_script("mobile: setAppearance", {"style": "dark"})

#Set light mode on the mobile
def set_light_mode(driver):
    driver.execute_script("mobile: setAppearance", {"style": "light"})