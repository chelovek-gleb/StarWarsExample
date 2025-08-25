import requests

base_url = "https://swapi.info/api/"
people_key = "people/"


class PeopleActions():

    def get_people(self):
        get_url = f'{base_url}{people_key}'
        result = requests.get(get_url)
        return result

    def get_people_id(self, people_id):
        get_url = f'{base_url}{people_key}{people_id}'
        result = requests.get(get_url)
        return result
