import time
import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.gestures import swipe_up, swipe_down, set_light_mode,set_dark_mode

############################################### SMOKE TESTS #############################################

# S1 -Launch the application
    #Steps: Launch the app.
    #Asserts: Home/landing element visible within 10s; no crash.
@pytest.mark.smoke
def test_s1_app_launch(driver):
    # Give some time to app load
    time.sleep(10)

    # Search title by  Accessibility ID
    title = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Backyards")

    assert title.is_displayed(), "The app didn't show the Home page"

# S2 -Verify on birds view if there are birds on the list
    #Steps: Wait for birds list to load.
    #Asserts: ≥1 cells present; no error/placeholder banners.
@pytest.mark.smoke
def test_s2_list_render(driver):
    time.sleep(3)
    birds_button= driver.find_element(AppiumBy.ACCESSIBILITY_ID,"Birds")
    birds_button.click()
    time.sleep(3)

    grid = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "BirdsNavigationStack_Grid")
    assert grid.is_displayed(), "The app didn't show the Bird View"
    birds = grid.find_elements(
        AppiumBy.IOS_PREDICATE,
        'type == "XCUIElementTypeStaticText"'
    )
    assert len(birds) > 0
    print(" birds:", len(birds))

# S3- Basic Accessibility
    #Steps: Inspect home title and first cell.
    #Asserts: Locatable by accessibility id (or stable fallback).
@pytest.mark.smoke
def test_s3_basic_accessibility(driver):
    # Search title by  Accessibility ID
    time.sleep(1)
    title = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Backyards")
    assert title.is_displayed(), "The app didn't show the Home page"

    #Navigation Bar
    birds_tab = driver.find_element(AppiumBy.ACCESSIBILITY_ID,"Birds")
    assert birds_tab.is_displayed(), "Birds Tab is not accessible"

    plant_tab = driver.find_element(AppiumBy.ACCESSIBILITY_ID,"Plants")
    assert plant_tab.is_displayed(), "Plants Tab is not accessible"

    account_tab = driver.find_element(AppiumBy.ACCESSIBILITY_ID,"Account")
    assert account_tab.is_displayed(), "Account Tab is not accessible"

    #Cards
    cards = driver.find_elements(
            AppiumBy.IOS_CLASS_CHAIN,
            '**/XCUIElementTypeButton[`name BEGINSWITH "BackyardGridItem_ZStack_"`]'
        )
    assert len(cards) > 0, "We didnt find any cards"


########################################### NAVIGATION TESTS ############################################
# N1 -Open first detail & go back
    #Steps: Tap first cell → verify detail → navigate Back.
    #Asserts: Detail header visible; list visible again after Back.
#Select card from Backyards view
@pytest.mark.navigation
def test_n1_open_card_and_go_back(driver):
    #Select card
    select_card = driver.find_element(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeButton[`name BEGINSWITH "BackyardGridItem_ZStack_"`]'
    )
    select_card.click()
    time.sleep(2)
    #NavBar is visible
    navigation_bar = driver.find_element(AppiumBy.IOS_CLASS_CHAIN,'**/XCUIElementTypeNavigationBar')
    time.sleep(2)
    assert navigation_bar.is_displayed(), "The is no Navigation Bar"

    #Go Back
    back_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "BackButton")
    back_button.click()
    time.sleep(2)
    # Tittle is visible
    title = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Backyards")
    assert title.is_displayed(), "The app didn't go back to the desired View"

# N2 -Scroll list (down/up)
    #Steps: Scroll to bottom, then to top.
    #Asserts: List scrolls smoothly; no visual glitches.
@pytest.mark.navigation
def test_n2_scroll_list(driver):
    title = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Backyards")
    assert title.is_displayed(), "The app didn't show the Home page"
    time.sleep(2)
    # Swipe Up
    swipe_up(driver)
    time.sleep(1)
    #Swipe Down
    swipe_down(driver)
    time.sleep(1)

# N3- Deep navigation path
    #Open item A → Back → open item B.
    #Asserts: Correct titles for A and B; no stale state.
# Select two cards  from Backyards view
@pytest.mark.navigation
def test_n3_select_two_cards(driver):
    #Get cards
    cards = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeButton[`name BEGINSWITH "BackyardGridItem_ZStack_" AND label != "Favorite"`]'
    )
    assert len(cards) >= 2, "There is less than 2 cards on the page"

    #Get Title Cards
    titles = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeStaticText[`name BEGINSWITH "BackyardGridItem_ZStack_"`]'
    )

    # Card A
    card_A = cards[0]
    card_A_title= titles[0].get_attribute("label")
    print("Card A title :", card_A_title)
    card_A.click()
    time.sleep(2)
    detail_title_A= driver.find_element(AppiumBy.IOS_CLASS_CHAIN, '**/XCUIElementTypeNavigationBar').get_attribute("name")
    print("Detail title card A:", detail_title_A)
    assert card_A_title == detail_title_A, "Card A titles do not match"
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "BackButton").click()
    time.sleep(1)

    # Card B
    card_B = cards[1]
    card_B_title = titles[1].get_attribute("label")
    print("Card B title :", card_B_title)
    card_B.click()
    time.sleep(2)
    detail_title_B = driver.find_element(AppiumBy.IOS_CLASS_CHAIN, '**/XCUIElementTypeNavigationBar').get_attribute(
        "name")
    print("Detail title card B:", detail_title_B)
    assert card_B_title == detail_title_B, "Card A titles do not match"

    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "BackButton").click()

#N4 -Pull to refresh TEST (NOT AVAILABLE)

# N5 -External Entry
    #Steps: From detail, use any in-app link/button to another screen (e.g., “See more”).
    #Asserts: Target screen loads and is interactable; Back returns to previous context.
@pytest.mark.navigation
def test_n5_go_to_link_on_view_account(driver):
    #Go to account section
    account_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Account")
    assert account_button.is_displayed(), "The Tab account is not visible"
    account_button.click()
    time.sleep(3)

    #Select Button Pass
    link_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Get Backyard Birds Pass")
    assert link_button.is_displayed(), "The link is not visible"
    link_button.click()
    time.sleep(3)

    #Subscription popup
    wait = WebDriverWait(driver, 10)
    popup_container = wait.until(
        EC.visibility_of_element_located(
            (AppiumBy.IOS_PREDICATE, 'name == "Subscription Store View Container"')
        )
    )
    assert popup_container.is_displayed(), "The popup is not visible"
    # Close
    close_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "xmark")
    close_button.click()



############################################### FUNCTIONAL FLOWS  TESTS #############################################
#F1 -Toggle Favorite
#Steps: Open first item → toggle favorite ON → verify → toggle OFF.
#Asserts: Favorite state toggles (attribute/value change); icon reflects state.

"""
#This test case it's not going to work because the state selected never change even when you click on the
#toogle and you see the visual change
@pytest.mark.functional
def test_f1_toggle_favorite(driver):
    # Get cards
    cards = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeButton[`name BEGINSWITH "BackyardGridItem_ZStack_" AND label != "Favorite"`]'
    )
    # Select card
    card_A = cards[0]
    card_A.click()
    time.sleep(2)
    # --- FAV BUTTON --
    favorite_button = driver.find_element(
        AppiumBy.IOS_PREDICATE,
        'type == "XCUIElementTypeButton" AND name == "Favorite"'
    )
    assert favorite_button.is_displayed(), "The favorite button is not visible"
    #See status  Toggle
    initial_selected = favorite_button.get_attribute("selected")
    print("Favorite.selected initial status =", initial_selected)
    initial_state = (initial_selected == "true")
    favorite_button.click()
    time.sleep(2)
    #New status Toggle
    new_selected = favorite_button.get_attribute("selected")
    print("Favorite.selected after click =", new_selected)
    new_state = (new_selected == "true")
    assert initial_state != new_state, (
        f"Status didn't change. Before: {initial_state}, After: {new_state}"
    )
"""

# F2 -Detail content validation
#Steps: Open any item.
#Asserts: Hero image visible; common/scientific name visible; primary CTA enabled.
@pytest.mark.functional
def test_f2_detail_content_validation(driver):
    # Get cards
    cards = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeButton[`name BEGINSWITH "BackyardGridItem_ZStack_" AND label != "Favorite"`]'
    )
    # Get Title Cards
    titles = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeStaticText[`name BEGINSWITH "BackyardGridItem_ZStack_"`]'
    )
    #
    card_A = cards[0]
    #Find all images on the detail view
    hero_images = driver.find_elements(AppiumBy.CLASS_NAME, "XCUIElementTypeImage")
    assert len(hero_images) > 0, "No images found in detail view"
    hero = hero_images[0]
    assert hero.is_displayed(), "Hero image is not visible in detail"

    card_A_title = titles[0].get_attribute("label")
    print("Card A title :", card_A_title)
    card_A.click()
    time.sleep(2)
    detail_title_A = driver.find_element(AppiumBy.IOS_CLASS_CHAIN, '**/XCUIElementTypeNavigationBar').get_attribute(
        "name")
    print("Detail title card A:", detail_title_A)
    assert card_A_title == detail_title_A, "Card A titles do not match"

    time.sleep(2)
    # --- FAV BUTTON --
    favorite_button = driver.find_element(
        AppiumBy.IOS_PREDICATE,
        'type == "XCUIElementTypeButton" AND name == "Favorite"'
    )

    assert favorite_button.is_displayed(), "Favorite CTA is not visible in detail"
    assert favorite_button.is_enabled(), "Favorite CTA is not enabled in detail"

    time.sleep(2)
    # --- BIRD FOOD ---
    bird_food = driver.find_element(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeOther[`name BEGINSWITH "Bird Food/"`]'
    )
    assert bird_food.is_displayed(), "Bird Food is not visible"
    assert bird_food.is_enabled(), "Bird Food is not enabled"
    # -- WATER DROP --
    water_drop = driver.find_element(
        AppiumBy.IOS_PREDICATE,
        'type == "XCUIElementTypeOther" AND label == "Water Drop"'
    )
    assert water_drop.is_displayed(), "Water Drop is not visible"
    assert water_drop.is_enabled(), "Water Drop is not enabled"

    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "BackButton").click()

#F3 -search/ Filter
    #Steps: Enter query; capture results count; clear.
    #Asserts: Results > 0 for valid query; list resets after clear.
@pytest.mark.functional
def test_f3_search_filter(driver):
    time.sleep(3)
    birds_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Birds")
    birds_button.click()
    time.sleep(1)

    #List of birds on the screen
    initial_birds = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeStaticText[`name BEGINSWITH "BirdsNavigationStack_GridItem_"`]'
    )
    initial_ids = {bird.get_attribute("name") for bird in initial_birds}
    initial_count = len(initial_ids)

    print("Total birds:", initial_count)
    assert initial_count > 0, "there is not any result, cannot test the filter"

    #Search the bird that u want e.g Dove
    search_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID,"Search")
    search_field.click()
    search_field.send_keys("Dove\n")

    # Filter
    filtered_labels = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeStaticText[`name BEGINSWITH "BirdsNavigationStack_GridItem_"`]'
    )
    filtered_ids = {bird.get_attribute("name") for bird in filtered_labels}
    filtered_count = len(filtered_ids)

    print("'Dove':", filtered_count)
    assert filtered_count > 0, "the search didnt return any results"

    time.sleep(3)

    search_field.clear()
    time.sleep(3)
    close_button= driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Close")
    close_button.click()
#F4 -Retain state after navigation

#F5 Empty/edge search
    #Steps: Search for nonsense term (e.g., “zzzz”).
    #Asserts: Empty state or “no results” message shown (no crash).
@pytest.mark.functional
def test_f5_empty_search(driver):
    time.sleep(3)
    birds_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Birds")
    birds_button.click()
    time.sleep(1)

    # List of birds on the screen
    initial_birds = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeStaticText[`name BEGINSWITH "BirdsNavigationStack_GridItem_"`]'
    )
    initial_ids = {bird.get_attribute("name") for bird in initial_birds}
    initial_count = len(initial_ids)

    print("Birds:", initial_count)
    assert initial_count > 0, "there is not any result, cannot test the filter"

    # Search for something that is not on the list
    search_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Search")
    search_field.click()
    search_field.send_keys("zzz\n")

    # Filter
    filtered_labels = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeStaticText[`name BEGINSWITH "BirdsNavigationStack_GridItem_"`]'
    )
    filtered_ids = {bird.get_attribute("name") for bird in filtered_labels}
    filtered_count = len(filtered_ids)

    print("'zzz':", filtered_count)
    assert filtered_count == 0, "Empty state"

    time.sleep(3)

    search_field.clear()
    time.sleep(3)
    close_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Close")
    close_button.click()

# F6 - Sort or Category switch (NOT present)
# F7 -Time format (12-hour AM/PM) regression
# F8 — Dark mode basic
    #Pre: Set Simulator Appearance to Dark.
    #Steps: Open home and a detail screen.
    #Asserts: Critical text is readable; buttons visible/enabled.
@pytest.mark.functional
def test_f8_dark_appearance(driver):

    time.sleep(3)
    set_dark_mode(driver)
    time.sleep(3)

    title = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Backyards")
    assert title.is_displayed(), "The app didn't show the Home page"

    # Navigation Bar
    birds_tab = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Birds")
    assert birds_tab.is_displayed(), "Birds Tab is not accessible"

    plant_tab = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Plants")
    assert plant_tab.is_displayed(), "Plants Tab is not accessible"

    account_tab = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Account")
    assert account_tab.is_displayed(), "Account Tab is not accessible"

    # Cards
    cards = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeButton[`name BEGINSWITH "BackyardGridItem_ZStack_"`]'
    )
    assert len(cards) > 0, "We didnt find any cards"
    time.sleep(3)
    #Go back to ligth Mode
    set_light_mode(driver)

# F9 — Offline/low-connectivity placeholder (if the app fetches data)
    #Pre: Disable network on Simulator (or mock).
    #Steps: Launch/open list.
    #Asserts: Graceful error/placeholder; no infinite spinner.
@pytest.mark.functional
def test_f9_connectivity_off(driver):
    # Pre: Disable network on macOS

    #Go to Birds view
    birds_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Birds")
    birds_button.click()
    time.sleep(2)

    # Verify Title
    title = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Birds")
    assert title.is_displayed(), "app crahs in offline mode."

    # 3. Verify if any message exits e.g "No Internet"
    try:
        offline_msg = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "No Internet Connection")
        assert offline_msg.is_displayed()
    except:
        print("No offline banner.")

# F10 — Start-up performance sanity
#Steps: Measure time from launch to home visible.
#Asserts: Under agreed threshold (e.g., ≤ 3s on local simulator).
@pytest.mark.functional
def test_f10_startup_performance(driver):

    start_time = time.time()

    # launching app
    title = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "Backyards")
        )
    )
    assert title.is_displayed(), "Home/Backyards is not visible after startup"

    elapsed = time.time() - start_time
    print(f"Startup time: {elapsed:.2f} seconds")

    assert elapsed <= 3, f"Startup too slow: {elapsed:.2f}s (> 3s)"


# F11 — Idempotent favorite flow
# F12 — Screenshot on failure



