import pytest
import dimail 


def test_client_get_token_ok(client):
    with client.use_identity("admin"):
        token = client.get_token()
    assert token is not None

    # Admin can get a token for toto
    with client.use_identity("admin"):
        user = client.post_user(dimail.raw.models.CreateUser(
            name="toto",
            password="youplaboum",
            is_admin=False,
            perms = [],
        ))
        assert client.last_response.status_code == 201
        assert isinstance(user, dimail.raw.models.User)
        totoken = client.get_token("toto")
    assert totoken is not None

    # Same as above but different syntax
    with client.use_identity("admin"):
        with client.use_identity("toto"):
            totoken2 = client.get_token()
    assert totoken2 is not None
    assert totoken == totoken2


def test_client_get_token_wrong_password(client):
    client.add_identity(login="admin", password="wrong-password")
    with client.use_identity("admin"):
        token = client.get_token()
    assert token is None
