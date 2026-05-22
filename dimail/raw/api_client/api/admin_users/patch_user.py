from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.not_found import NotFound
from ...models.permission_denied import PermissionDenied
from ...models.update_user import UpdateUser
from ...models.user import User
from ...types import Response


def _get_kwargs(
    user: str,
    *,
    body: UpdateUser,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/users/{user}".format(
            user=quote(str(user), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | NotFound | PermissionDenied | User | None:
    if response.status_code == 200:
        response_200 = User.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PermissionDenied.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = NotFound.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user: str,
    *,
    client: AuthenticatedClient,
    body: UpdateUser,
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]:
    """Patch User

     Updates a user

    Args:
        user (str):
        body (UpdateUser): UpdateUser model.

            Attributes:
                name (str): User name.
                password (str): User password.
                is_admin (bool): Admin flag.
                perms (list[str]): Global perms to add (begins with a +), to remove (begins with a -),
                    or to set (no perm begins either with a + or a -)
                acls (list[str]): ACLs to add (begins with a +), to remove (begins with a -), or to
                    set (no perm begins with a + or a -)
                identities (list[str]): Identities to add, remove or set (same +/- rule)

            Example:
                >>> user = UpdateUser(name="user", password="password", is_admin=False)
                >>> print(user.name)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]
    """

    kwargs = _get_kwargs(
        user=user,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user: str,
    *,
    client: AuthenticatedClient,
    body: UpdateUser,
) -> Any | HTTPValidationError | NotFound | PermissionDenied | User | None:
    """Patch User

     Updates a user

    Args:
        user (str):
        body (UpdateUser): UpdateUser model.

            Attributes:
                name (str): User name.
                password (str): User password.
                is_admin (bool): Admin flag.
                perms (list[str]): Global perms to add (begins with a +), to remove (begins with a -),
                    or to set (no perm begins either with a + or a -)
                acls (list[str]): ACLs to add (begins with a +), to remove (begins with a -), or to
                    set (no perm begins with a + or a -)
                identities (list[str]): Identities to add, remove or set (same +/- rule)

            Example:
                >>> user = UpdateUser(name="user", password="password", is_admin=False)
                >>> print(user.name)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | NotFound | PermissionDenied | User
    """

    return sync_detailed(
        user=user,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    user: str,
    *,
    client: AuthenticatedClient,
    body: UpdateUser,
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]:
    """Patch User

     Updates a user

    Args:
        user (str):
        body (UpdateUser): UpdateUser model.

            Attributes:
                name (str): User name.
                password (str): User password.
                is_admin (bool): Admin flag.
                perms (list[str]): Global perms to add (begins with a +), to remove (begins with a -),
                    or to set (no perm begins either with a + or a -)
                acls (list[str]): ACLs to add (begins with a +), to remove (begins with a -), or to
                    set (no perm begins with a + or a -)
                identities (list[str]): Identities to add, remove or set (same +/- rule)

            Example:
                >>> user = UpdateUser(name="user", password="password", is_admin=False)
                >>> print(user.name)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]
    """

    kwargs = _get_kwargs(
        user=user,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user: str,
    *,
    client: AuthenticatedClient,
    body: UpdateUser,
) -> Any | HTTPValidationError | NotFound | PermissionDenied | User | None:
    """Patch User

     Updates a user

    Args:
        user (str):
        body (UpdateUser): UpdateUser model.

            Attributes:
                name (str): User name.
                password (str): User password.
                is_admin (bool): Admin flag.
                perms (list[str]): Global perms to add (begins with a +), to remove (begins with a -),
                    or to set (no perm begins either with a + or a -)
                acls (list[str]): ACLs to add (begins with a +), to remove (begins with a -), or to
                    set (no perm begins with a + or a -)
                identities (list[str]): Identities to add, remove or set (same +/- rule)

            Example:
                >>> user = UpdateUser(name="user", password="password", is_admin=False)
                >>> print(user.name)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | NotFound | PermissionDenied | User
    """

    return (
        await asyncio_detailed(
            user=user,
            client=client,
            body=body,
        )
    ).parsed
