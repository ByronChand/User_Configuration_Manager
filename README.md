# User Configuration Manager

This Python project implements a **User Configuration Manager** that allows users to manage their settings, such as **theme**, **notifications**, and **volume**. The manager provides functions to **add**, **update**, **delete**, and **view** user settings in a case-insensitive manner.

---

## Features

* **Add Setting:** Add a new setting with a key-value pair.
* **Update Setting:** Update the value of an existing setting.
* **Delete Setting:** Remove a setting from the dictionary.
* **View Settings:** Display all current settings in a readable format.

All keys and values are converted to **lowercase** to prevent duplicates due to case differences.

---

## Installation

No external libraries are needed. Ensure you have **Python 3.x** installed.

---

## Usage

1. **Create a dictionary for user settings:**

```python
test_settings = {
    'theme': 'Dark',
    'notifications': 'Enabled',
    'volume': 50
}
```

2. **Add a new setting:**

```python
add_setting(test_settings, ('Language', 'English'))
# Output: "Setting 'language' added with value 'english' successfully!"
```

3. **Update an existing setting:**

```python
update_setting(test_settings, ('Volume', '75'))
# Output: "Setting 'volume' updated to '75' successfully!"
```

4. **Delete a setting:**

```python
delete_setting(test_settings, 'theme')
# Output: "Setting 'theme' deleted successfully!"
```

5. **View all settings:**

```python
print(view_setting(test_settings))
# Output:
# Current User Settings:
# Theme: dark
# Notifications: enabled
# Volume: 50
```

---

## Functions

### `add_setting(settings_dict, new_setting)`

* Adds a key-value pair to the dictionary if the key does not exist.
* Converts key and value to lowercase.
* Returns a success or error message.

### `update_setting(settings_dict, new_setting)`

* Updates the value of an existing key in the dictionary.
* Converts key and value to lowercase.
* Returns a success or error message.

### `delete_setting(settings_dict, key)`

* Deletes a setting by key (case-insensitive).
* Returns a success or error message.

### `view_setting(settings_dict)`

* Displays all current settings in a readable format.
* Returns a message if no settings are available.

---

## Lab Assignment / Problem Description

```
Build a User Configuration Manager
In this lab, you will build a User Configuration Manager that allows users to manage their settings such as theme, language, and notifications. You will implement functions to add, update, delete, and view user settings.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

You should define a function named add_setting with two parameters representing a dictionary of settings and a tuple containing a key-value pair

add_setting function should:

Convert the key and value to lowercase.
If the key setting exists, return Setting '[key]' already exists! Cannot add a new setting with this name.
If the key setting doesn't exist, add the key-value pair to the given dictionary of settings and return Setting '[key]' added with value '[value]' successfully!.
The messages returned should have the key and value in lowercase.
You should define a function named update_setting with two parameters representing a dictionary of settings and a tuple containing a key-value pair.

update_setting function should:

Convert the key and value to lowercase.
If the key setting exists, update its value in the given dictionary of settings and return: Setting '[key]' updated to '[value]' successfully!
If the key setting doesn't exist, return Setting '[key]' does not exist! Cannot update a non-existing setting.
The messages returned should have the key and value in lowercase.
You should define a function named delete_setting with two parameters representing a dictionary of settings and a key.

delete_setting function should:

Convert the key passed to lowercase.
If the key setting exists, remove the key-value pair from the given dictionary of settings and return Setting '[key]' deleted successfully!
If the key setting does not exist, return Setting not found!
The messages returned should have the key in lowercase.
You should define a function named view_settings with one parameter representing a dictionary of settings.

view_settings function should:

Return No settings available. if the given dictionary of settings is empty.
If the dictionary contains any settings, return a string displaying the settings. The string should start with Current User Settings: followed by the key-value pairs, each on a new line and with the key capitalized. For example, view_settings({'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'}) should return:
Current User Settings:
Theme: dark
Notifications: enabled
Volume: high

For testing the code, you should create a dictionary named test_settings to store some user configuration preferences.
```