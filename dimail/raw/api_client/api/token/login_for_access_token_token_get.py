from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.token import Token
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    username: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_username: None | str | Unset
    if isinstance(username, Unset):
        json_username = UNSET
    else:
        json_username = username
    params["username"] = json_username

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/token/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | Token | None:
    if response.status_code == 200:
        response_200 = Token.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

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
) -> Response[Any | HTTPValidationError | Token]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    username: None | str | Unset = UNSET,
) -> Response[Any | HTTPValidationError | Token]:
    """Login For Access Token

     Route to get a token for the user.

    Args:
        user (User): the user requesting the token
        username (str): the user to get the token for, if it is not the same

    Returns:
        Token: the token for the user (user, or username if we are dealing
        with a managed user and user is managing username)

    Raises:
        HTTPException: if the user is not a basic user

    Args:
        username (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | Token]
    """

    kwargs = _get_kwargs(
        username=username,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    username: None | str | Unset = UNSET,
) -> Any | HTTPValidationError | Token | None:
    """Login For Access Token

     Route to get a token for the user.

    Args:
        user (User): the user requesting the token
        username (str): the user to get the token for, if it is not the same

    Returns:
        Token: the token for the user (user, or username if we are dealing
        with a managed user and user is managing username)

    Raises:
        HTTPException: if the user is not a basic user

    Args:
        username (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | Token
    """

    return sync_detailed(
        client=client,
        username=username,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    username: None | str | Unset = UNSET,
) -> Response[Any | HTTPValidationError | Token]:
    """Login For Access Token

     Route to get a token for the user.

    Args:
        user (User): the user requesting the token
        username (str): the user to get the token for, if it is not the same

    Returns:
        Token: the token for the user (user, or username if we are dealing
        with a managed user and user is managing username)

    Raises:
        HTTPException: if the user is not a basic user

    Args:
        username (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | Token]
    """

    kwargs = _get_kwargs(
        username=username,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    username: None | str | Unset = UNSET,
) -> Any | HTTPValidationError | Token | None:
    """Login For Access Token

     Route to get a token for the user.

    Args:
        user (User): the user requesting the token
        username (str): the user to get the token for, if it is not the same

    Returns:
        Token: the token for the user (user, or username if we are dealing
        with a managed user and user is managing username)

    Raises:
        HTTPException: if the user is not a basic user

    Args:
        username (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | Token
    """

    return (
        await asyncio_detailed(
            client=client,
            username=username,
        )
    ).parsed
