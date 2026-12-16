import pytest

import app
import app_fixed


def get(module, uid, auth=None):
    headers = {'X-User-ID': auth} if auth else {}
    return module.app.test_client().get(f'/user/{uid}/data', headers=headers)


def test_vulnerable_leaks_data():
    r = get(app, '1', '2')
    assert r.status_code == 200
    assert r.get_json() == {'data': 'secret1'}


@pytest.mark.parametrize('uid, auth, status', [
    ('1', '1', 200),    # собственик
    ('1', '2', 403),    # чужд потребител
    ('1', None, 401),   # без хедър
    ('1', '99', 200),   # админ
    ('5', '2', 403),    # не издава дали uid съществува
    ('5', '99', 404),
])
def test_fixed(uid, auth, status):
    assert get(app_fixed, uid, auth).status_code == status
