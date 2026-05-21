from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.allowed import Allowed
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    *,
    body: Allowed,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/allows/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Allowed | Any | HTTPValidationError | None:
    if response.status_code == 201:
        response_201 = Allowed.from_dict(response.json())

        return response_201

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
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
) -> Response[Allowed | Any | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: Allowed,
) -> Response[Allowed | Any | HTTPValidationError]:
    """Post Allow

     Give allows of a domain to a user

    Args:
        body (Allowed): Allowed model.

            Attributes:
                user (str): User name.
                domain (str): Domain name.

            Example:
                >>> allowed = Allowed(user="user", domain="example.com")
                >>> print(allowed.user)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Allowed | Any | HTTPValidationError]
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
    body: Allowed,
) -> Allowed | Any | HTTPValidationError | None:
    """Post Allow

     Give allows of a domain to a user

    Args:
        body (Allowed): Allowed model.

            Attributes:
                user (str): User name.
                domain (str): Domain name.

            Example:
                >>> allowed = Allowed(user="user", domain="example.com")
                >>> print(allowed.user)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Allowed | Any | HTTPValidationError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: Allowed,
) -> Response[Allowed | Any | HTTPValidationError]:
    """Post Allow

     Give allows of a domain to a user

    Args:
        body (Allowed): Allowed model.

            Attributes:
                user (str): User name.
                domain (str): Domain name.

            Example:
                >>> allowed = Allowed(user="user", domain="example.com")
                >>> print(allowed.user)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Allowed | Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: Allowed,
) -> Allowed | Any | HTTPValidationError | None:
    """Post Allow

     Give allows of a domain to a user

    Args:
        body (Allowed): Allowed model.

            Attributes:
                user (str): User name.
                domain (str): Domain name.

            Example:
                >>> allowed = Allowed(user="user", domain="example.com")
                >>> print(allowed.user)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Allowed | Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
