import pytest
import dimail 




def test_client_anonymous_gets_error():
    client = dimail.Client(
        url="http://localhost:8000"
    )
    with pytest.raises(Exception, match="No known password for None"):
        response = client.get_token()

def test_client_wrong_password_gets_error():
    client = dimail.Client(
        url="http://localhost:8022"
    )
    client.add_identity(login="toto", password="wrong-password")

    with client.use_identity("toto"):
        response = client.get_token()

    assert client.last_response.status_code == 403
    assert isinstance(client.last_response.parsed, dimail.raw.models.PermissionDenied)
   