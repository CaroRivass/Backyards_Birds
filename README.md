BackyardBirds iOS automation tests using Python, Pytest, and Appium.

The tests are grouped into smoke, navigation, and functional tests.  
Markers are used to run each group: smoke, navigation, functional.

Project files:
- conftest.py: sets up the Appium driver.
- pytest.ini: contains marker configuration.
- requirements.txt: python dependencies.
- tests/test_sample.py: contains all tests.

Setup:
1. Install dependencies:
   pip install -r requirements.txt
2. Install Appium:
   npm install -g appium@3.1.1
3. Install xcuitest driver:
   appium driver install xcuitest
4. Start Appium:
   appium

Run all tests:
   pytest -v

Run smoke tests:
   pytest -m smoke -v

Run navigation tests:
   pytest -m navigation -v

Run functional tests:
   pytest -m functional -v


Note:
- test_f9_connectivity_off (Needs to disable network on macOS before running the test )
  - Command to run the test_f9: pytest -k test_f9_connectivity_off -v 