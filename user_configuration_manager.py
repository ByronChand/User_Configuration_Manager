test_settings = {
    'theme': 'Dark',
    'notifications': 'Enabled',
    'volume': 50
}
# Function to add (key, value) pairs in your chosen dictionary
def add_setting(settings_dict, new_setting):

    # If settings_dict is not a dictionary, it will return an error
    if not isinstance(settings_dict, dict):
        return 'Invalid Format: settings_dict must be a dictionary.'

    # If new_setting is not a tuple containing exactly two items, it will return an error
    if not isinstance(new_setting, tuple) or len(new_setting) != 2:
        return 'Invalid Format: new_setting must be a tuple containing (key, value) pairs.'

    # Unpacking tuple into it's own variables. CANNOT do "new_setting = key, value"
    key, value = new_setting

    # Turns all the letters in the key and value into lowercase
    key = key.lower()
    value = str(value).lower()

    # Makes it so that you can check the dictionary without it being case-sensitive. if you did "if key in settings_dict" and no for loop, it would make it case-sensitive and you might ahve duplicates such as Theme and theme as two different keys.
    for existing_key in settings_dict:
        if existing_key.lower() == key: # Lowers the existing key and checks if it's equal to the given key
            return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    settings_dict[key] = value # Adds a key value pair in the dictionary
    return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(settings_dict, new_setting):

    if not isinstance(settings_dict, dict):
        return 'Invalid Format: settings_dict must be a dictionary.'

    if not isinstance(new_setting, tuple) or len(new_setting) != 2:
        return 'Invalid Format: new_setting must be a tuple containing (key, value) pairs.'

    key, value = new_setting

    key = key.lower()
    value = str(value).lower()

# Changed this to the for loop so that you can search through the dictionary without it being case-sensitive
#   if key in settings_dict:
#       settings_dict[key] = value
#
    for existing_key in settings_dict:
        if existing_key.lower() == key:
            settings_dict[existing_key] = value
            return f"Setting '{key}' updated to '{value}' successfully!"
        
    # No need for "if key not in settings_dict" because if it's not in there we can just return not found message at the end of the function
    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


def delete_setting(settings_dict, key):

    if not isinstance(settings_dict, dict):
        return 'Invalid Format: settings_dict must be a dictionary.'

    key = key.lower()

    # converting dictionary into list for safer key removal
    for existing_key in list(settings_dict):
        if existing_key.lower() == key:
            settings_dict.pop(existing_key) # removes (key, value) pair from dictionary
            return f"Setting '{key}' deleted successfully!"
    
    return 'Setting not found!'


def view_setting(settings_dict):

    if not isinstance(settings_dict, dict):
        return 'Invalid Format: settings_dict must be a dictionary.'

    if not settings_dict:
        return 'No settings available.'

    result = 'Current User Settings:\n'

    #unpacks dictionary into key and value variables then addes them using += to the result by also capitalizing the first letter for the key.
    for key, value in settings_dict.items():
        result += f'{key.capitalize()}: {value}\n'
    
    return result.strip() # use strip method to remove empty line at the end

print(view_setting(test_settings))