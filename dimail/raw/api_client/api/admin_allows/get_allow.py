from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.allowed import Allowed
from ...models.http_validation_error import HTTPValidationError
from ...models.permission_denied import PermissionDenied
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    username: str | Unset = "",
    domain: str | Unset = "",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["username"] = username

    params["domain"] = domain

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/allows/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | PermissionDenied | list[Allowed] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Allowed.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PermissionDenied.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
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
) -> Response[Any | HTTPValidationError | PermissionDenied | list[Allowed]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    username: str | Unset = "",
    domain: str | Unset = "",
) -> Response[Any | HTTPValidationError | PermissionDenied | list[Allowed]]:
    """Get Allows

     Get all the allows matching the query string

    Args:
        username (str | Unset):  Default: ''.
        domain (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | PermissionDenied | list[Allowed]]
    """

    kwargs = _get_kwargs(
        username=username,
        domain=domain,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    username: str | Unset = "",
    domain: str | Unset = "",
) -> Any | HTTPValidationError | PermissionDenied | list[Allowed] | None:
    """Get Allows

     Get all the allows matching the query string

    Args:
        username (str | Unset):  Default: ''.
        domain (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | PermissionDenied | list[Allowed]
    """

    return sync_detailed(
        client=client,
        username=username,
        domain=domain,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    username: str | Unset = "",
    domain: str | Unset = "",
) -> Response[Any | HTTPValidationError | PermissionDenied | list[Allowed]]:
    """Get Allows

     Get all the allows matching the query string

    Args:
        username (str | Unset):  Default: ''.
        domain (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | PermissionDenied | list[Allowed]]
    """

    kwargs = _get_kwargs(
        username=username,
        domain=domain,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    username: str | Unset = "",
    domain: str | Unset = "",
) -> Any | HTTPValidationError | PermissionDenied | list[Allowed] | None:
    """Get Allows

     Get all the allows matching the query string

    Args:
        username (str | Unset):  Default: ''.
        domain (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | PermissionDenied | list[Allowed]
    """

    return (
        await asyncio_detailed(
            client=client,
            username=username,
            domain=domain,
        )
    ).parsed
