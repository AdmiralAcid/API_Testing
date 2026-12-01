import json
import allure
from utils.api import GoogleMapsAPI
from requests import Response
from utils.checking import Checking

'''Create, alter and delete place in Google Maps API'''
@allure.epic("Test creating new location")
class TestCreatePlace():

    @allure.description("Creating, changing and deleting new location")
    def test_create_new_place(self):
        print('Method: POST')
        result_post: Response = GoogleMapsAPI.create_new_place()
        check_post = result_post.json()

        place_id = check_post.get('place_id')
        Checking.check_status_code(result_post, 200)
        Checking.check_field_existence(result_post, ['status', 'place_id', 'scope', 'reference', 'id'])
        Checking.check_json_value(result_post, 'status', 'OK')
        # token = json.loads(result_post.text)
        # print(list(token))

        print('Method: GET')
        result_get: Response = GoogleMapsAPI.check_place(place_id)
        Checking.check_status_code(result_get, 200)
        Checking.check_json_value(result_get, 'address', '29, side layout, cohen 09')

        print('Method: PUT')
        result_put: Response = GoogleMapsAPI.put_place(place_id)
        Checking.check_status_code(result_put, 200)
        Checking.check_field_existence(result_put, ['msg'])
        Checking.check_json_value(result_put, 'msg', 'Address successfully updated')

        print('Method: DELETE')
        result_del: Response = GoogleMapsAPI.delete_place(place_id)
        Checking.check_status_code(result_del, 200)
        Checking.check_field_existence(result_del, ['status'])
        Checking.check_json_value(result_del, 'status', 'OK')

        print('All operations successful')
