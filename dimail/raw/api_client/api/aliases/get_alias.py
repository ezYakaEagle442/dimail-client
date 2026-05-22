from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alias import Alias
from ...models.http_validation_error import HTTPValidationError
from ...models.moving import Moving
from ...models.not_found import NotFound
from ...models.permission_denied import PermissionDenied
from ...types import UNSET, Response, Unset


def _get_kwargs(
    domain_name: str,
    *,
    user_name: str | Unset = "",
    destination: str | Unset = "",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["user_name"] = user_name

    params["destination"] = destination

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/domains/{domain_name}/aliases/".format(
            domain_name=quote(str(domain_name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Alias.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    domain_name: str,
    *,
    client: AuthenticatedClient,
    user_name: str | Unset = "",
    destination: str | Unset = "",
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias]]:
    """Get Alias

     Gets aliases matching the query parameters for a domain

    Args:
        domain_name (str):
        user_name (str | Unset):  Default: ''.
        destination (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias]]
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
    *,
    client: AuthenticatedClient,
    user_name: str | Unset = "",
    destination: str | Unset = "",
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias] | None:
    """Get Alias

     Gets aliases matching the query parameters for a domain

    Args:
        domain_name (str):
        user_name (str | Unset):  Default: ''.
        destination (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias]
    """

    return sync_detailed(
        domain_name=domain_name,
        client=client,
        user_name=user_name,
        destination=destination,
    ).parsed


async def asyncio_detailed(
    domain_name: str,
    *,
    client: AuthenticatedClient,
    user_name: str | Unset = "",
    destination: str | Unset = "",
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias]]:
    """Get Alias

     Gets aliases matching the query parameters for a domain

    Args:
        domain_name (str):
        user_name (str | Unset):  Default: ''.
        destination (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias]]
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
    *,
    client: AuthenticatedClient,
    user_name: str | Unset = "",
    destination: str | Unset = "",
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias] | None:
    """Get Alias

     Gets aliases matching the query parameters for a domain

    Args:
        domain_name (str):
        user_name (str | Unset):  Default: ''.
        destination (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | Moving | NotFound | PermissionDenied | list[Alias]
    """

    return (
        await asyncio_detailed(
            domain_name=domain_name,
            client=client,
            user_name=user_name,
            destination=destination,
        )
    ).parsed
