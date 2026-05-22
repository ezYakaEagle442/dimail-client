from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.moving import Moving
from ...models.not_found import NotFound
from ...models.permission_denied import PermissionDenied
from ...types import Response


def _get_kwargs(
    domain_name: str,
    user_name: str,
    destination: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/domains/{domain_name}/aliases/{user_name}/{destination}".format(
            domain_name=quote(str(domain_name), safe=""),
            user_name=quote(str(user_name), safe=""),
            destination=quote(str(destination), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PermissionDenied.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = NotFound.from_dict(response.json())

        return response_404

    if response.status_code == 410:
        response_410 = Moving.from_dict(response.json())

        return response_410

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    domain_name: str,
    user_name: str,
    destination: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied]:
    """Delete Alias

     Deletes an alias. When destination=all, will remove all the destinations for an alias.

    Args:
        domain_name (str):
        user_name (str):
        destination (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
        user_name=user_name,
        destination=destination,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    domain_name: str,
    user_name: str,
    destination: str,
    *,
    client: AuthenticatedClient,
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | None:
    """Delete Alias

     Deletes an alias. When destination=all, will remove all the destinations for an alias.

    Args:
        domain_name (str):
        user_name (str):
        destination (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | Moving | NotFound | PermissionDenied
    """

    return sync_detailed(
        domain_name=domain_name,
        user_name=user_name,
        destination=destination,
        client=client,
    ).parsed


async def asyncio_detailed(
    domain_name: str,
    user_name: str,
    destination: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied]:
    """Delete Alias

     Deletes an alias. When destination=all, will remove all the destinations for an alias.

    Args:
        domain_name (str):
        user_name (str):
        destination (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
        user_name=user_name,
        destination=destination,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    domain_name: str,
    user_name: str,
    destination: str,
    *,
    client: AuthenticatedClient,
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | None:
    """Delete Alias

     Deletes an alias. When destination=all, will remove all the destinations for an alias.

    Args:
        domain_name (str):
        user_name (str):
        destination (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | Moving | NotFound | PermissionDenied
    """

    return (
        await asyncio_detailed(
            domain_name=domain_name,
            user_name=user_name,
            destination=destination,
            client=client,
        )
    ).parsed
