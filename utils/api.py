from utils.http_methods import HttpMethods

base_url = "https://rahulshettyacademy.com"
key = "?key=qaclick123"

'''Google Maps API testing methods'''
class GoogleMapsAPI():

    @staticmethod
    def create_new_place():
        '''Creates new location by POST'''

        json_to_post = {
            "location": {
            "lat": -38.383494,
            "lng": 33.427362
            }, "accuracy": 50,
            "name": "Frontline house",
            "phone_number": "(+91) 983 893 3937",
            "address": "29, side layout, cohen 09",
            "types": [
             "shoe park",
            "shop"
             ],
             "website": "http://google.com",
            "language": "French-IN"
        }

        post_resource = "/maps/api/place/add/json"  # resource for POST
        post_url = base_url + post_resource + key
        print(post_url)
        result_post = HttpMethods.post(post_url, json_to_post)
        print (result_post.text)

        return result_post

    @staticmethod
    def check_place(place_id):
        '''Checks if location exists by sending GET method'''

        get_resource = "/maps/api/place/get/json"  # resource for GET
        get_url = base_url + get_resource + key + "&place_id=" + place_id
        print(get_url)
        result_get = HttpMethods.get(get_url)
        print(result_get.text)

        return result_get

    @staticmethod
    def put_place(place_id):
        '''Change location by sending PUT method'''

        get_resource = "/maps/api/place/update/json"  # resource for PUT
        json_for_update_new_location = {
            "place_id": place_id,
            "address": "100 Lenina street, RU",
            "key": "qaclick123"
        }
        put_url = base_url + get_resource + key
        print(put_url)
        result_put = HttpMethods.put(put_url, json_for_update_new_location)
        print(result_put.text)

        return result_put

    @staticmethod
    def delete_place(place_id):
        '''Delete location by sending DELETE method'''

        del_resource = "/maps/api/place/delete/json"  # resource for DELETE
        json_for_delete_location = {
            "place_id": place_id,
        }
        del_url = base_url + del_resource + key
        print(del_url)
        result_del = HttpMethods.put(del_url, json_for_delete_location)
        print(result_del.text)

        return result_del
