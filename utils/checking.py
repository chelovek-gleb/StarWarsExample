import jsonschema


class Checking():
    """Класс с методами для проверок"""

    def check_status_code(self, result, status_code):
        """Метод для проверки статус кода"""
        assert status_code == result.status_code, 'ОШИБКА, Статус-код не совпадает'
        print(f"Успешно! Статус код = {result.status_code}")

    def validate_json_schema(self, data, schema):
        try:
            jsonschema.validate(data, schema)
            print("JSON валиден!")
        except jsonschema.ValidationError as e:
            print("Ошибка схемы!", e.message)