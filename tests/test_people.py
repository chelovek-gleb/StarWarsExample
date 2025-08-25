import pytest

def test_all_people(check, people_actions): #Передаем фикстурой экземпляры класса
    """тест на формат ответа непустой json """
    result = people_actions.get_people()
    check.check_status_code(result, 200)
    content_type = result.headers.get("Content-Type", "") #Сохраняем content-type
    assert "application/json" in content_type, f"Ожидали получить JSON в заголовке, получили {content_type}"
    data = result.json()

    assert isinstance(data, (dict, list)), f"Ожидали JSON-словарь/список, получили {type(data)}"

    assert data, "JSON пустой!" #получаем True если ответ не пустой
    print('JSON не пустой!')

    
@pytest.mark.parametrize("people_id, expected_name", [(1, 'Luke Skywalker'),
    (2, 'C-3PO'),
    (3, 'R2-D2'),
    ])
def test_people_id_name(people_id, expected_name, check, people_actions): 
    """Параметрезированный тест, проверяет существующий id и поле name"""
    result = people_actions.get_people_id(people_id)
    check.check_status_code(result, 200)
    name = result.json().get('name')
    assert name == expected_name, f'Имя {name} не совпадает с {expected_name}!' 
    print(f'Имя {name} совпадает с {expected_name}!')
    

@pytest.mark.parametrize("bad_id, expected_status", [('aab', 404),
    (-1, 404), 
    (0, 404),
    (150, 404)
    ])
def test_people_id_negative(people_actions, bad_id, expected_status, check):
    """Негативный тест, проверяет не существующий id, получаем 404"""
    result = people_actions.get_people_id(bad_id)
    check.check_status_code(result, expected_status)

    