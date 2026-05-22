from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.conflict import Conflict
from ...models.create_user import CreateUser
from ...models.http_validation_error import HTTPValidationError
from ...models.permission_denied import PermissionDenied
from ...models.user import User
from ...types import Response


def _get_kwargs(
    *,
    body: CreateUser,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Conflict | HTTPValidationError | PermissionDenied | User | None:
    if response.status_code == 201:
        response_201 = User.from_dict(response.json())

        return response_201

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PermissionDenied.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = Conflict.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Conflict | HTTPValidationError | PermissionDenied | User]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateUser,
) -> Response[Any | Conflict | HTTPValidationError | PermissionDenied | User]:
    """Post User

     Create a user. The password is mandatory, the special value password=no means the user has no
    password and cannot be authenticated using a password (the user can still get a token, from an admin
    or from his manager if they are managed).

    Args:
        body (CreateUser): CreateUser model.

            Attributes:
                name (str): User name.
                password (str): User password.
                is_admin (bool): Admin flag.
                perms (list[str]): Global perms to give to that user
                acls (list[str]): ACLs to give to that user
                identites (list[tr]): Identities that are associated to that user

            Example:
                >>> user = CreateUser(name="user", password="password", is_admin=False)
                >>> print(user.name)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Conflict | HTTPValidationError | PermissionDenied | User]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateUser,
) -> Any | Conflict | HTTPValidationError | PermissionDenied | User | None:
    """Post User

     Create a user. The password is mandatory, the special value password=no means the user has no
    password and cannot be authenticated using a password (the user can still get a token, from an admin
    or from his manager if they are managed).

    Args:
        body (CreateUser): CreateUser model.

            Attributes:
                name (str): User name.
                password (str): User password.
                is_admin (bool): Admin flag.
                perms (list[str]): Global perms to give to that user
                acls (list[str]): ACLs to give to that user
                identites (list[tr]): Identities that are associated to that user

            Example:
                >>> user = CreateUser(name="user", password="password", is_admin=False)
                >>> print(user.name)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Conflict | HTTPValidationError | PermissionDenied | User
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateUser,
) -> Response[Any | Conflict | HTTPValidationError | PermissionDenied | User]:
    """Post User

     Create a user. The password is mandatory, the special value password=no means the user has no
    password and cannot be authenticated using a password (the user can still get a token, from an admin
    or from his manager if they are managed).

    Args:
        body (CreateUser): CreateUser model.

            Attributes:
                name (str): User name.
                password (str): User password.
                is_admin (bool): Admin flag.
                perms (list[str]): Global perms to give to that user
                acls (list[str]): ACLs to give to that user
                identites (list[tr]): Identities that are associated to that user

            Example:
                >>> user = CreateUser(name="user", password="password", is_admin=False)
                >>> print(user.name)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Conflict | HTTPValidationError | PermissionDenied | User]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateUser,
) -> Any | Conflict | HTTPValidationError | PermissionDenied | User | None:
    """Post User

     Create a user. The password is mandatory, the special value password=no means the user has no
    password and cannot be authenticated using a password (the user can still get a token, from an admin
    or from his manager if they are managed).

    Args:
        body (CreateUser): CreateUser model.

            Attributes:
                name (str): User name.
                password (str): User password.
                is_admin (bool): Admin flag.
                perms (list[str]): Global perms to give to that user
                acls (list[str]): ACLs to give to that user
                identites (list[tr]): Identities that are associated to that user

            Example:
                >>> user = CreateUser(name="user", password="password", is_admin=False)
                >>> print(user.name)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Conflict | HTTPValidationError | PermissionDenied | User
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
