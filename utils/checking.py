'''Methods for requst checking'''
import json
from requests import Response


class Checking():

    @staticmethod
    def check_status_code(response: Response, status_code):
        '''Method to check the status code'''
        assert status_code == response.status_code
        if response.status_code == status_code:
            print('Success: Status code is ' + str(status_code))
        else:
            print('Failure: Status code is ' + str(status_code))

    @staticmethod
    def check_field_existence(response: Response, expected_value):
        '''Method to check the field existence'''
        token = json.loads(response.text)
        assert list(token) == expected_value
        print('All fields exist')

    @staticmethod
    def check_json_value(response: Response, field_name, expected_value):
        '''Method to check the json value exist'''
        check = response.json()
        check_info = check.get(field_name)
        assert check_info == expected_value
        print(field_name + ' is right')

    @staticmethod
    def check_json_word_in_value(response: Response, field_name, search_word):
        '''Method to search for certain word in json value'''
        check = response.json()
        check_info = check.get(field_name)
        if search_word in check_info:
            print('Search word ' + search_word + ' is in the value')
        else:
            print('Search word ' + search_word + ' is not in the value')