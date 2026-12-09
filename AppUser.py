"""
Module Challenge 13
Description: External Class File and Object Inheritance
Author: Ron Hrubec
MIT License 2026
Filename: AppUser.py
"""

import datetime
class AppUser:
    """
    Represents a generic application user.
    Attributes:
        user_name (str)
        contact (str)
        origin (datetime)
        last_seen (datetime)
        """

    def __init__(self, user_name='unknown', contact='undefined'):
        self.user_name = user_name
        self.contact = contact
        self.origin = datetime.datetime.now()
        self.last_seen = self.origin

        #Setter & Getter for user_name
    def set_user_name(self, name):
            self.user_name = name
    def get_user_name(self):
            return self.user_name

    # Setter & Getter for contact
    def set_contact (self, new_contact):
        self.contact = new_contact
    def get_contact(self):
        return self.contact

            # Getter for origin
    def get_origin(self):
        return self.origin

        # Getter and setter for last_seen
    def get_last_seen(self):
            return self.last_seen
    def set_last_seen(self):
            self.last_seen =datetime.datetime.now()

    def display_data(self):
            print (f'User Name: {self.user_name}')
            print (f'Contact: {self.contact}')
            print (f'Created On: {self.origin}')
            print (f'Last Seen: {self.last_seen}')
