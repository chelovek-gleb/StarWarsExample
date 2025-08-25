import pytest

@pytest.mark.parametrize("people_id", [1, 2, 3])
def test_schema_json(people_id, people_actions, check):
    """Тест схемы json, указаны обязательные ключи, если будут еще - ошибки не будет"""
    schema = {
        "type": "object",
        "required": ["name", "birth_year", "gender", "homeworld", "films", "species", "vehicles", "starships", "created", "edited", "url"],
        "properties": {
            "name": {"type": "string"},
            "birth_year": {"type": "string"},
            "gender": {"type": "string"},
            "homeworld": {"type": "string"},
            "films": {"type": "array"},
            "species": {"type": "array"},
            "vehicles": {"type": "array"},
            "starships": {"type": "array"},
            "created": {"type": "string"},
            "edited": {"type": "string"},
            "url": {"type": "string"}

        }

    }

    result = people_actions.get_people_id(people_id)
    check.check_status_code(result, 200)
    data = result.json()
    check.validate_json_schema(data, schema)


 
  