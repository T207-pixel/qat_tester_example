# -*- coding: utf-8 -*-

"""
Definitions of all objects used by the tests
"""

main_window = {
    'type': 'QMainWindow',
    'objectName': 'mainWindow'
}

hello_label = {
    'type': 'QLabel',
    'objectName': 'helloLabel'
}

change_button = {
    'type': 'QPushButton',
    'objectName': 'changeButton'
}

# Map a unique name to each object definition.
# These names will be used in feature files.
bdd_mapping = {
    'Main Window': main_window,
    'Hello Label': hello_label,
    'Change Button': change_button
}