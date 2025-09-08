# QA Engineer Test Automation – AltTester Homework

This project is a small automation task using **Unity + AltTester** and **Python (pytest)**.  
It demonstrates how to connect to a Unity app, locate UI elements, and verify their behavior with automated tests.

---

## 📂 Project Structure
```
qa-engineer-test-automation/
│
├── Tests/ # Automated test scripts
│ ├── test_button.py # Checks if the Submit button is interactable
│ ├── test_counter.py # Verifies the counter behavior when pressing the button
│
├── README.md # This file
├── requirements.txt # Python dependencies
└── .gitignore # Excluded files/folders
```
## ⚙️ Installation & Setup

Follow these steps to set up and run the project:

1. **Clone the repository**
  ```
   git clone https://github.com/Gatiskk/qa-engineer-test-automation.git
   ```
2. **Go to projects location**
```
   cd qa-engineer-test-automation
   ```
3. **Install Python dependencies**

Make sure you have Python 3.9+ installed. Then run:
```
pip install -r requirements.txt
```

### Start Unity with AltTester SDK

    4.1 Open the Unity project (qa-engineer-test) in Unity Hub.

    4.2 Open the scene that contains:

        SubmitButton

        Count (counter label)

    4.3 In the menu, go to AltTester → AltId → Add AltId to every object in active scene. Save the scene.

    4.4 Press Play ▶️ in Unity.

    4.5 In the Game view, you should see the green AltTester panel (showing 127.0.0.1 : 13000).

    4.6 Click Restart on that panel.

### Start AltTester Desktop (server)

    5.1. Open AltTester Desktop.

    5.2. Go to Built-in AltTester Server.

    5.3 Toggle Server Status → ON (port 13000).

The status should show Running.

Unity’s green panel should now change to Connected ✅.

### Run the tests

In a terminal from the repo root, run:
```
pytest -v -s
```
### Expected output

All tests should pass:
```
Tests/test_button.py::test_button_is_interactable                       PASSED
Tests/test_counter.py::test_counter_increases_when_button_pressed        PASSED
Tests/test_counter.py::test_counter_exactly_10_after_10_presses          PASSED
