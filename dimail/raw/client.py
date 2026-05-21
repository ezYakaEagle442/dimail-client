from __future__ import annotations

import typing

from clientele import api as clientele_api
from . import config, schemas

client = clientele_api.APIClient(config=config.Config())


@client.get(
    "/users/{user_name}",
    response_map={200: schemas.User, 422: schemas.HTTPValidationError},
)
async def get_user_users(
    user_name: str, result: schemas.HTTPValidationError | schemas.User
) -> schemas.HTTPValidationError | schemas.User:
    """Get User

    Get a user by name
    """
    return result


@client.delete("/users/{user_name}")
async def delete_user_users(
    user_name: str, result: schemas.HTTPValidationError
) -> schemas.HTTPValidationError:
    """Delete User

    Delete a user by name
    """
    return result


@client.get(
    "/users/identity/{proconnect}",
    response_map={200: schemas.User, 422: schemas.HTTPValidationError},
)
async def get_user_by_identity_users_identity(
    proconnect: str, result: schemas.HTTPValidationError | schemas.User
) -> schemas.HTTPValidationError | schemas.User:
    """Get User By Identity

    Get a user by name
    """
    return result


@client.get("/users/")
async def get_users_users(
    result: schemas.ResponseGetUsersUsersGet,
) -> schemas.ResponseGetUsersUsersGet:
    """Get Users

    Get all users
    """
    return result


@client.post(
    "/users/", response_map={201: schemas.User, 422: schemas.HTTPValidationError}
)
async def post_user_users(
    data: schemas.CreateUser, result: schemas.HTTPValidationError | schemas.User
) -> schemas.HTTPValidationError | schemas.User:
    """Post User

    Create a user. The password is mandatory, the special value password=no means the user has no password and cannot be authenticated using a password (the user can still get a token, from an admin or from his manager if they are managed).
    """
    return result


@client.patch(
    "/users/{user}", response_map={200: schemas.User, 422: schemas.HTTPValidationError}
)
async def patch_user_users(
    user: str,
    data: schemas.UpdateUser,
    result: schemas.HTTPValidationError | schemas.User,
) -> schemas.HTTPValidationError | schemas.User:
    """Patch User

    Updates a user
    """
    return result


@client.get(
    "/domains/{domain_name}/check",
    response_map={200: schemas.Domain, 422: schemas.HTTPValidationError},
)
async def check_domain_domains(
    domain_name: str, result: schemas.Domain | schemas.HTTPValidationError
) -> schemas.Domain | schemas.HTTPValidationError:
    """Vérifie l'état de la configuration du domaine mail

    Vérifie l'état de la configuration du domaine mail :
        - DNS
        - certificats
        - DKIM
        - SPF
    """
    return result


@client.get(
    "/domains/{domain_name}",
    response_map={
        200: schemas.Domain,
        404: schemas.NotFound,
        422: schemas.HTTPValidationError,
    },
)
async def get_domain_domains(
    domain_name: str,
    result: schemas.Domain | schemas.HTTPValidationError | schemas.NotFound,
) -> schemas.Domain | schemas.HTTPValidationError | schemas.NotFound:
    """Get a domain

    Get a domain by name
    """
    return result


@client.patch(
    "/domains/{domain_name}",
    response_map={200: schemas.Domain, 422: schemas.HTTPValidationError},
)
async def patch_domain_domains(
    domain_name: str,
    data: schemas.UpdateDomain,
    result: schemas.Domain | schemas.HTTPValidationError,
) -> schemas.Domain | schemas.HTTPValidationError:
    """Update a domain

    Update a domain by name
    """
    return result


@client.delete("/domains/{domain_name}")
async def delete_domain_domains(
    domain_name: str, result: schemas.HTTPValidationError
) -> schemas.HTTPValidationError:
    """Delete a domain

    Delete a domain and all its data
    """
    return result


@client.get(
    "/domains/{domain_name}/fix",
    response_map={200: schemas.Domain, 422: schemas.HTTPValidationError},
)
async def fix_domain_domains(
    domain_name: str, result: schemas.Domain | schemas.HTTPValidationError
) -> schemas.Domain | schemas.HTTPValidationError:
    """Rend le domaine mail utilisable puis lance un check

    effectue si nécessaire des opérations de maintenance sur le domaine mail pour qu'il soit utilisable :
        - corrige le mode de delivery SMTP
        - corrige les clés DKIM
        - corrige le context Open Xchange
        - crée le certificat et vérifie la configuration DNS
    """
    return result


@client.get("/domains/")
async def get_domains(result: schemas.ResponseGetDomains) -> schemas.ResponseGetDomains:
    """Get all domains

    Get all domains
    """
    return result


@client.post(
    "/domains/", response_map={201: schemas.Domain, 422: schemas.HTTPValidationError}
)
async def post_domain_domains(
    data: schemas.CreateDomain,
    result: schemas.Domain | schemas.HTTPValidationError,
    no_check: typing.Optional[str] = None,
) -> schemas.Domain | schemas.HTTPValidationError:
    """Create a domain

    Create a new domain
    """
    return result


@client.get(
    "/domains/{domain_name}/spec",
    response_map={
        200: schemas.SpecDomainDomains200Response,
        422: schemas.HTTPValidationError,
    },
)
async def spec_domain_domains(
    domain_name: str,
    result: schemas.HTTPValidationError | schemas.SpecDomainDomains200Response,
) -> schemas.HTTPValidationError | schemas.SpecDomainDomains200Response:
    """Spec Domain"""
    return result


@client.delete("/allows/{domain_name}/{user_name}")
async def delete_allow_allows(
    domain_name: str, user_name: str, result: schemas.HTTPValidationError
) -> schemas.HTTPValidationError:
    """Delete Allow

    Remove user allows of a domain
    """
    return result


@client.get(
    "/allows/",
    response_map={
        200: schemas.ResponseGetAllowsAllowsGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_allows_allows(
    result: schemas.HTTPValidationError | schemas.ResponseGetAllowsAllowsGet,
    username: typing.Optional[str] = None,
    domain: typing.Optional[str] = None,
) -> schemas.HTTPValidationError | schemas.ResponseGetAllowsAllowsGet:
    """Get Allows

    Get all allows
    """
    return result


@client.post(
    "/allows/", response_map={201: schemas.Allowed, 422: schemas.HTTPValidationError}
)
async def post_allow_allows(
    data: schemas.Allowed, result: schemas.Allowed | schemas.HTTPValidationError
) -> schemas.Allowed | schemas.HTTPValidationError:
    """Post Allow

    Give allows of a domain to a user
    """
    return result


@client.get(
    "/token/", response_map={200: schemas.Token, 422: schemas.HTTPValidationError}
)
async def login_for_access_token_token(
    result: schemas.HTTPValidationError | schemas.Token,
    username: typing.Optional[str | None] = None,
) -> schemas.HTTPValidationError | schemas.Token:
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
    """
    return result


@client.get("/domains/{domain_name}/mailboxes/{user_name}")
async def get_mailbox_domains(
    user_name: str, domain_name: str, result: schemas.Mailbox
) -> schemas.Mailbox:
    """Get Mailbox

    Fetch a mailbox user_name in domain domain_name (user_name@domain_name)
    """
    return result


@client.post(
    "/domains/{domain_name}/mailboxes/{user_name}",
    response_map={201: schemas.NewMailbox, 422: schemas.HTTPValidationError},
)
async def post_mailbox_domains(
    user_name: str,
    domain_name: str,
    data: schemas.CreateMailbox,
    result: schemas.HTTPValidationError | schemas.NewMailbox,
) -> schemas.HTTPValidationError | schemas.NewMailbox:
    """Post Mailbox

    Create a mailbox in dovecot and OX
    """
    return result


@client.patch("/domains/{domain_name}/mailboxes/{user_name}")
async def patch_mailbox_domains(
    domain_name: str,
    user_name: str,
    data: schemas.UpdateMailbox,
    result: schemas.Mailbox,
) -> schemas.Mailbox:
    """Patch Mailbox

    Update a mailbox
    """
    return result


@client.delete("/domains/{domain_name}/mailboxes/{user_name}")
async def delete_mailbox_domains(
    domain_name: str, user_name: str, result: schemas.HTTPValidationError
) -> schemas.HTTPValidationError:
    """Delete Mailbox

    Delete a mailbox by name
    """
    return result


@client.post(
    "/domains/{domain_name}/mailboxes/{user_name}/force_password",
    response_map={200: schemas.NewMailbox, 422: schemas.HTTPValidationError},
)
async def force_password_domains(
    user_name: str,
    domain_name: str,
    data: schemas.MailboxForcePassword,
    result: schemas.HTTPValidationError | schemas.NewMailbox,
) -> schemas.HTTPValidationError | schemas.NewMailbox:
    """Force Password

    Force the password of a mailbox in dovecot and OX
    """
    return result


@client.get(
    "/domains/{domain_name}/mailboxes/{user_name}/identities",
    response_map={
        200: schemas.ResponseGetIdentitiesDomainsDomainNameMailboxesUserNameIdentitiesGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_identities_domains(
    domain_name: str,
    user_name: str,
    result: schemas.HTTPValidationError
    | schemas.ResponseGetIdentitiesDomainsDomainNameMailboxesUserNameIdentitiesGet,
) -> (
    schemas.HTTPValidationError
    | schemas.ResponseGetIdentitiesDomainsDomainNameMailboxesUserNameIdentitiesGet
):
    """Get Identities

    Get pro-connect identities allowed to access a mailbox
    """
    return result


@client.get(
    "/domains/{domain_name}/mailboxes/",
    response_map={
        200: schemas.ResponseGetMailboxesDomainsDomainNameMailboxesGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_mailboxes_domains(
    domain_name: str,
    result: schemas.HTTPValidationError
    | schemas.ResponseGetMailboxesDomainsDomainNameMailboxesGet,
) -> (
    schemas.HTTPValidationError
    | schemas.ResponseGetMailboxesDomainsDomainNameMailboxesGet
):
    """Get Mailboxes

    Get all mailboxes in a domain
    """
    return result


@client.post(
    "/domains/{domain_name}/mailboxes/{user_name}/identities/{identity}",
    response_map={
        201: schemas.PostIdentitiesDomains201Response,
        422: schemas.HTTPValidationError,
    },
)
async def post_identities_domains(
    domain_name: str,
    user_name: str,
    identity: str,
    data: None,
    result: schemas.HTTPValidationError | schemas.PostIdentitiesDomains201Response,
) -> schemas.HTTPValidationError | schemas.PostIdentitiesDomains201Response:
    """Post Identities

    Add a pro-connect identity to a mailbox
    """
    return result


@client.post(
    "/domains/{domain_name}/mailboxes/{user_name}/code",
    response_map={201: schemas.MailboxCode, 422: schemas.HTTPValidationError},
)
async def post_mailbox_code_domains(
    user_name: str,
    domain_name: str,
    data: schemas.CreateMailboxCode,
    result: schemas.HTTPValidationError | schemas.MailboxCode,
) -> schemas.HTTPValidationError | schemas.MailboxCode:
    """Post Mailbox Code

    Generate a mailbox access code
    """
    return result


@client.post(
    "/domains/{domain_name}/mailboxes/{user_name}/reset_password",
    response_map={200: schemas.NewMailbox, 422: schemas.HTTPValidationError},
)
async def reset_password_domains(
    user_name: str,
    domain_name: str,
    data: None,
    result: schemas.HTTPValidationError | schemas.NewMailbox,
) -> schemas.HTTPValidationError | schemas.NewMailbox:
    """Reset Password

    Reset the password of a mailbox in dovecot and OX
    """
    return result


@client.post(
    "/domains/{domain_name}/mailboxes/{user_name}/check_password",
    response_map={
        200: schemas.ResponseCheckPasswordDomainsDomainNameMailboxesUserNameCheckPasswordPost,
        422: schemas.HTTPValidationError,
    },
)
async def check_password_domains(
    user_name: str,
    domain_name: str,
    data: schemas.MailboxPassword,
    result: schemas.HTTPValidationError
    | schemas.ResponseCheckPasswordDomainsDomainNameMailboxesUserNameCheckPasswordPost,
) -> (
    schemas.HTTPValidationError
    | schemas.ResponseCheckPasswordDomainsDomainNameMailboxesUserNameCheckPasswordPost
):
    """Check Password

    Check the password of a mailbox in dovecot and OX
    """
    return result


@client.get(
    "/v2/domains/{domain_name}/mailboxes/",
    response_map={
        200: schemas.ResponseGetMailboxesV2V2DomainsDomainNameMailboxesGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_mailboxes_v2_v2_domains(
    domain_name: str,
    result: schemas.HTTPValidationError
    | schemas.ResponseGetMailboxesV2V2DomainsDomainNameMailboxesGet,
    with_extras: typing.Optional[bool] = None,
) -> (
    schemas.HTTPValidationError
    | schemas.ResponseGetMailboxesV2V2DomainsDomainNameMailboxesGet
):
    """Get Mailboxes V2

    Get all mailboxes in a domain
    """
    return result


@client.get("/v2/domains/{domain_name}/mailboxes/{user_name}")
async def get_mailbox_v2_v2_domains(
    user_name: str,
    domain_name: str,
    result: schemas.Mailbox2,
    with_extras: typing.Optional[bool] = None,
) -> schemas.Mailbox2:
    """Get Mailbox V2

    Fetch a mailbox user_name in domain domain_name (user_name@domain_name)
    """
    return result


@client.post(
    "/v2/domains/{domain_name}/mailboxes/{user_name}",
    response_map={201: schemas.NewMailbox, 422: schemas.HTTPValidationError},
)
async def post_mailbox_v2_v2_domains(
    user_name: str,
    domain_name: str,
    data: schemas.CreateMailbox2,
    result: schemas.HTTPValidationError | schemas.NewMailbox,
) -> schemas.HTTPValidationError | schemas.NewMailbox:
    """Post Mailbox V2

    Create a mailbox in dovecot
    """
    return result


@client.patch("/v2/domains/{domain_name}/mailboxes/{user_name}")
async def patch_mailbox_v2_v2_domains(
    domain_name: str,
    user_name: str,
    data: schemas.UpdateMailbox2,
    result: schemas.Mailbox2,
) -> schemas.Mailbox2:
    """Patch Mailbox V2

    Update a mailbox
    """
    return result


@client.get("/domains/{domain_name}/mailboxes/{user_name}/master_of/{secondary_email}")
async def get_master_domains(
    user_name: str, domain_name: str, secondary_email: str, result: schemas.Secondary
) -> schemas.Secondary:
    """Get Master"""
    return result


@client.post(
    "/domains/{domain_name}/mailboxes/{user_name}/master_of/{secondary_email}",
    response_map={201: schemas.Secondary, 422: schemas.HTTPValidationError},
)
async def post_master_domains(
    user_name: str,
    domain_name: str,
    secondary_email: str,
    data: schemas.CreateSecondary,
    result: schemas.HTTPValidationError | schemas.Secondary,
) -> schemas.HTTPValidationError | schemas.Secondary:
    """Post Master

    Create a secondary mailbox, in IMAP and Open-Xchange
    """
    return result


@client.delete(
    "/domains/{domain_name}/mailboxes/{user_name}/master_of/{secondary_email}"
)
async def delete_master_domains(
    domain_name: str,
    user_name: str,
    secondary_email: str,
    result: schemas.HTTPValidationError,
) -> schemas.HTTPValidationError:
    """Delete Master

    Delete a secondary account
    """
    return result


@client.get("/domains/{domain_name}/mailboxes/{user_name}/master_of")
async def get_masters_domains(
    user_name: str,
    domain_name: str,
    result: schemas.ResponseGetMastersDomainsDomainNameMailboxesUserNameMasterOfGet,
) -> schemas.ResponseGetMastersDomainsDomainNameMailboxesUserNameMasterOfGet:
    """Get Masters"""
    return result


@client.get("/domains/{domain_name}/mailboxes/{user_name}/mastered_by")
async def get_mastereds_domains(
    user_name: str,
    domain_name: str,
    result: schemas.ResponseGetMasteredsDomainsDomainNameMailboxesUserNameMasteredByGet,
) -> schemas.ResponseGetMasteredsDomainsDomainNameMailboxesUserNameMasteredByGet:
    """Get Mastereds"""
    return result


@client.patch(
    "/domains/{domain_name}/aliases/{user_name}/{destination}",
    response_map={200: schemas.Alias, 422: schemas.HTTPValidationError},
)
async def patch_alias_domains(
    domain_name: str,
    user_name: str,
    destination: str,
    data: schemas.UpdateAlias,
    result: schemas.Alias | schemas.HTTPValidationError,
) -> schemas.Alias | schemas.HTTPValidationError:
    """Patch Alias

    Updates an alias. The only possible modification is the allow_to_send attribute.
    """
    return result


@client.delete("/domains/{domain_name}/aliases/{user_name}/{destination}")
async def delete_alias_domains(
    domain_name: str,
    user_name: str,
    destination: str,
    result: schemas.HTTPValidationError,
) -> schemas.HTTPValidationError:
    """Delete Alias

    Deletes an alias. When destination=all, will remove all the destinations for an alias.
    """
    return result


@client.get(
    "/domains/{domain_name}/aliases/",
    response_map={
        200: schemas.ResponseGetAliasDomainsDomainNameAliasesGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_alias_domains(
    domain_name: str,
    result: schemas.HTTPValidationError
    | schemas.ResponseGetAliasDomainsDomainNameAliasesGet,
    user_name: typing.Optional[str] = None,
    destination: typing.Optional[str] = None,
) -> schemas.HTTPValidationError | schemas.ResponseGetAliasDomainsDomainNameAliasesGet:
    """Get Alias

    Gets aliases for a domain
    """
    return result


@client.post(
    "/domains/{domain_name}/aliases/",
    response_map={201: schemas.Alias, 422: schemas.HTTPValidationError},
)
async def post_alias_domains(
    domain_name: str,
    data: schemas.CreateAlias,
    result: schemas.Alias | schemas.HTTPValidationError,
) -> schemas.Alias | schemas.HTTPValidationError:
    """Post Alias

    Creates an alias in postfix. To create an alias, one must be allowed to manage the domain.
    """
    return result


@client.patch(
    "/aliases/{user_name}@{domain_name}/{destination}",
    response_map={200: schemas.PubAlias, 422: schemas.HTTPValidationError},
)
async def patch_alias_aliases(
    user_name: str,
    domain_name: str,
    destination: str,
    data: schemas.UpdatePubAlias,
    result: schemas.HTTPValidationError | schemas.PubAlias,
) -> schemas.HTTPValidationError | schemas.PubAlias:
    """Patch Alias

    Change the description of a public alias
    """
    return result


@client.delete("/aliases/{user_name}@{domain_name}/{destination}")
async def delete_alias_aliases(
    user_name: str,
    domain_name: str,
    destination: str,
    result: schemas.HTTPValidationError,
) -> schemas.HTTPValidationError:
    """Delete Alias

    Delete a public alias
    """
    return result


@client.get(
    "/aliases",
    response_map={
        200: schemas.ResponseGetAliasesAliasesGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_aliases_aliases_get(
    destination: str,
    result: schemas.HTTPValidationError | schemas.ResponseGetAliasesAliasesGet,
) -> schemas.HTTPValidationError | schemas.ResponseGetAliasesAliasesGet:
    """Get Aliases

    Gets aliases for a domain
    """
    return result


@client.post(
    "/aliases", response_map={201: schemas.PubAlias, 422: schemas.HTTPValidationError}
)
async def post_alias_aliases_post(
    data: schemas.CreatePubAlias, result: schemas.HTTPValidationError | schemas.PubAlias
) -> schemas.HTTPValidationError | schemas.PubAlias:
    """Post Alias

    Creates a random public alias
    """
    return result


@client.get(
    "/aliases/domains",
    response_map={
        200: schemas.ResponseGetDomainsAliasesDomainsGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_domains_aliases_domains_get(
    destination: str,
    result: schemas.HTTPValidationError | schemas.ResponseGetDomainsAliasesDomainsGet,
) -> schemas.HTTPValidationError | schemas.ResponseGetDomainsAliasesDomainsGet:
    """Get Domains

    Gets available domains to create a public alias for a given destination
    """
    return result


@client.post(
    "/system/check_contexts",
    response_map={
        200: schemas.CheckContextsSystemCheckContextsPost200Response,
        422: schemas.HTTPValidationError,
    },
)
async def check_contexts_system_check_contexts_post(
    data: schemas.CheckContexts,
    result: schemas.CheckContextsSystemCheckContextsPost200Response
    | schemas.HTTPValidationError,
) -> (
    schemas.CheckContextsSystemCheckContextsPost200Response
    | schemas.HTTPValidationError
):
    """Check Contexts"""
    return result


@client.get(
    "/system/rate_limits/{name}",
    response_map={200: schemas.RateLimit, 422: schemas.HTTPValidationError},
)
async def get_rate_limit_system_rate_limits(
    name: str, result: schemas.HTTPValidationError | schemas.RateLimit
) -> schemas.HTTPValidationError | schemas.RateLimit:
    """Get Rate Limit

    Get a rate limit profile
    """
    return result


@client.post(
    "/system/rate_limits/{name}",
    response_map={201: schemas.RateLimit, 422: schemas.HTTPValidationError},
)
async def post_rate_limit_system_rate_limits(
    name: str,
    data: schemas.RateLimit,
    result: schemas.HTTPValidationError | schemas.RateLimit,
) -> schemas.HTTPValidationError | schemas.RateLimit:
    """Post Rate Limit

    Create a new rate limit profile
    """
    return result


@client.patch(
    "/system/rate_limits/{name}",
    response_map={200: schemas.RateLimit, 422: schemas.HTTPValidationError},
)
async def patch_rate_limit_system_rate_limits(
    name: str,
    data: schemas.RateLimit,
    result: schemas.HTTPValidationError | schemas.RateLimit,
) -> schemas.HTTPValidationError | schemas.RateLimit:
    """Patch Rate Limit

    Create a new rate limit profile
    """
    return result


@client.delete("/system/rate_limits/{name}")
async def delete_rate_limit_system_rate_limits(
    name: str, result: schemas.HTTPValidationError
) -> schemas.HTTPValidationError:
    """Delete Rate Limit

    Get a rate limit profile
    """
    return result


@client.get(
    "/system/disconnect/{domain_name}/{user_name}",
    response_map={
        200: schemas.GetDisconnectSystemDisconnect200Response,
        422: schemas.HTTPValidationError,
    },
)
async def get_disconnect_system_disconnect(
    domain_name: str,
    user_name: str,
    result: schemas.GetDisconnectSystemDisconnect200Response
    | schemas.HTTPValidationError,
) -> schemas.GetDisconnectSystemDisconnect200Response | schemas.HTTPValidationError:
    """Get Disconnect

    Terminate imap sessions of a user
    """
    return result


@client.get("/system/health_check")
async def get_health_check_system_health_check_get(
    result: schemas.ServerStatus,
) -> schemas.ServerStatus:
    """Get Health Check

        Route to get the health check status of the API server.

    Args:
        user (User): the user requesting the status

    Returns:
        Details, per module, of the health check status of the server.
        Only admins are allowed.

    Raises:
        HTTPException: if the user is not a basic user
    """
    return result


@client.get(
    "/system/mailbox_info/{domain_name}/{user_name}",
    response_map={200: schemas.MailboxInfo, 422: schemas.HTTPValidationError},
)
async def get_mailbox_info_system_mailbox_info(
    user_name: str,
    domain_name: str,
    result: schemas.HTTPValidationError | schemas.MailboxInfo,
) -> schemas.HTTPValidationError | schemas.MailboxInfo:
    """Get Mailbox Info

    Gives some technical informations about a mailbox
    """
    return result


@client.get(
    "/system/mailboxes_info/{domain_name}",
    response_map={
        200: schemas.ResponseGetMailboxesInfoSystemMailboxesInfoDomainNameGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_mailboxes_info_system_mailboxes_info(
    domain_name: str,
    result: schemas.HTTPValidationError
    | schemas.ResponseGetMailboxesInfoSystemMailboxesInfoDomainNameGet,
) -> (
    schemas.HTTPValidationError
    | schemas.ResponseGetMailboxesInfoSystemMailboxesInfoDomainNameGet
):
    """Get Mailboxes Info

    Gives some technical informations about a mailbox
    """
    return result


@client.get(
    "/system/mailqueue/{domain_name}/{user_name}",
    response_map={
        200: schemas.ResponseGetMailqueueSystemMailqueueDomainNameUserNameGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_mailqueue_system_mailqueue(
    domain_name: str,
    user_name: str,
    result: schemas.HTTPValidationError
    | schemas.ResponseGetMailqueueSystemMailqueueDomainNameUserNameGet,
) -> (
    schemas.HTTPValidationError
    | schemas.ResponseGetMailqueueSystemMailqueueDomainNameUserNameGet
):
    """Get Mailqueue

    List the queue_id for a destination address
    """
    return result


@client.get(
    "/system/move_mailbox/{domain_name}/{user_name}",
    response_map={
        200: schemas.GetMoveMailboxSystemMoveMailbox200Response,
        422: schemas.HTTPValidationError,
    },
)
async def get_move_mailbox_system_move_mailbox(
    user_name: str,
    domain_name: str,
    result: schemas.GetMoveMailboxSystemMoveMailbox200Response
    | schemas.HTTPValidationError,
) -> schemas.GetMoveMailboxSystemMoveMailbox200Response | schemas.HTTPValidationError:
    """Get Move Mailbox

    When a domain is moving <from>:<to>, moves a mailbox from <from> to <to>
    """
    return result


@client.get("/system/rate_limits")
async def get_rate_limits_system_rate_limits_get(
    result: schemas.ResponseGetRateLimitsSystemRateLimitsGet,
) -> schemas.ResponseGetRateLimitsSystemRateLimitsGet:
    """Get Rate Limits

    Get a rate limit profile
    """
    return result


@client.get("/system/shutdown")
async def get_shutdown_system_shutdown_get(
    result: schemas.GetShutdownSystemShutdownGet200Response,
) -> schemas.GetShutdownSystemShutdownGet200Response:
    """Get Shutdown"""
    return result


@client.get(
    "/system/store_info/{store_name}",
    response_map={200: schemas.StoreInfo, 422: schemas.HTTPValidationError},
)
async def get_store_info_system_store_info(
    store_name: str, result: schemas.HTTPValidationError | schemas.StoreInfo
) -> schemas.HTTPValidationError | schemas.StoreInfo:
    """Get Store Info

    Gives some technical informations about an imap_store
    """
    return result


@client.get("/system/stores_info")
async def get_stores_info_system_stores_info_get(
    result: schemas.ResponseGetStoresInfoSystemStoresInfoGet,
) -> schemas.ResponseGetStoresInfoSystemStoresInfoGet:
    """Get Stores Info

    Gives some technical informations about an imap_store
    """
    return result


@client.get("/system/tech_domain")
async def get_tech_domain_system_tech_domain_get(
    result: schemas.TechDomain,
) -> schemas.TechDomain:
    """Get Tech Domain

        Route to get the tech domain of the API server.

    Args:
        user (User): the user requesting the status

    Returns:
        ...

    Raises:
        HTTPException: if the user is not a basic user
    """
    return result


@client.get("/system/version")
async def get_version_system_version_get(
    result: schemas.ApiVersion,
) -> schemas.ApiVersion:
    """Get Version

        Route to get the running version of the API server

    Args:
        user (User): the user requesting the status

    Returns:
        Informations about the running version

    Raises:
        HTTPException: if the user is not a basic user
    """
    return result


@client.patch(
    "/system/import_domain/{domain_name}",
    response_map={
        200: schemas.ImportDomainSystemImportDomain200Response,
        422: schemas.HTTPValidationError,
    },
)
async def import_domain_system_import_domain(
    domain_name: str,
    data: schemas.ImportDomain,
    result: schemas.HTTPValidationError
    | schemas.ImportDomainSystemImportDomain200Response,
) -> schemas.HTTPValidationError | schemas.ImportDomainSystemImportDomain200Response:
    """Import Domain"""
    return result


@client.patch(
    "/system/database/{db_name}",
    response_map={
        200: schemas.PatchDatabaseSystemDatabase200Response,
        422: schemas.HTTPValidationError,
    },
)
async def patch_database_system_database(
    db_name: str,
    data: schemas.UpdateDatabase,
    result: schemas.HTTPValidationError
    | schemas.PatchDatabaseSystemDatabase200Response,
) -> schemas.HTTPValidationError | schemas.PatchDatabaseSystemDatabase200Response:
    """Patch Database"""
    return result


@client.post(
    "/system/database/{db_name}/{schema_name}",
    response_map={200: schemas.SchemaName, 422: schemas.HTTPValidationError},
)
async def post_database_system_database(
    db_name: str,
    schema_name: str,
    data: None,
    result: schemas.HTTPValidationError | schemas.SchemaName,
) -> schemas.HTTPValidationError | schemas.SchemaName:
    """Post Database"""
    return result


@client.get(
    "/logs/crashes/{crash_name}",
    response_map={200: schemas.ServerLogs, 422: schemas.HTTPValidationError},
)
async def get_crash_logs_crashes(
    crash_name: str, result: schemas.HTTPValidationError | schemas.ServerLogs
) -> schemas.HTTPValidationError | schemas.ServerLogs:
    """Get Crash"""
    return result


@client.delete("/logs/crashes/{crash_name}")
async def del_crash_logs_crashes(
    crash_name: str, result: schemas.HTTPValidationError
) -> schemas.HTTPValidationError:
    """Del Crash

    Delete the log file produced during a crash.
    """
    return result


@client.get("/logs/")
async def get_logs_logs(result: schemas.ServerLogs) -> schemas.ServerLogs:
    """Get Logs

        Route to get the logs from the API server.

    Args:
        user (User): the user requesting the status

    Raises:
        HTTPException: if the user is not a basic user
    """
    return result


@client.get("/logs/crashes")
async def get_crashes_logs_crashes_get(
    result: schemas.ResponseGetCrashesLogsCrashesGet,
) -> schemas.ResponseGetCrashesLogsCrashesGet:
    """Get Crashes"""
    return result


@client.post("/webhook/changepassword")
async def change_password_webhook_changepassword_post(
    data: None, result: schemas.ResponseChangePasswordWebhookChangepasswordPost
) -> schemas.ResponseChangePasswordWebhookChangepasswordPost:
    """Change Password

    Update the password of a mailbox in dovecot
    """
    return result


@client.get(
    "/public/domains/{domain_name}",
    response_map={
        200: schemas.GetDomainsPublicDomains200Response,
        422: schemas.HTTPValidationError,
    },
)
async def get_domains_public_domains(
    domain_name: str,
    result: schemas.GetDomainsPublicDomains200Response | schemas.HTTPValidationError,
) -> schemas.GetDomainsPublicDomains200Response | schemas.HTTPValidationError:
    """Checks if a domain is managed by our platform

    Is domain managed here ?
    """
    return result


@client.get(
    "/domains/{domain_name}/address/{user_name}",
    response_map={200: schemas.Address, 422: schemas.HTTPValidationError},
)
async def get_address_domains(
    domain_name: str,
    user_name: str,
    result: schemas.Address | schemas.HTTPValidationError,
) -> schemas.Address | schemas.HTTPValidationError:
    """Get Address

    Get informations on an address in a domain
    """
    return result


@client.delete("/identities/{proconnect}/{email}")
async def delete_identities_identities(
    proconnect: str, email: str, result: schemas.HTTPValidationError
) -> schemas.HTTPValidationError:
    """Delete Identities

    Delete a mailbox from a pro-connect identity
    """
    return result


@client.get(
    "/identities",
    response_map={
        200: schemas.ResponseGetIdentitiesIdentitiesGet,
        422: schemas.HTTPValidationError,
    },
)
async def get_identities_identities_get(
    identity: str,
    result: schemas.HTTPValidationError | schemas.ResponseGetIdentitiesIdentitiesGet,
) -> schemas.HTTPValidationError | schemas.ResponseGetIdentitiesIdentitiesGet:
    """Get Identities

    Get emails associated to a pro-connect identity
    """
    return result


@client.post("/identities")
async def post_identities_identities_post(
    data: schemas.CreateIdentity,
    result: schemas.PostIdentitiesIdentitiesPost201Response,
) -> schemas.PostIdentitiesIdentitiesPost201Response:
    """Post Identities

    Post a new mailbox for a pro-connect identity
    """
    return result


@client.get("/my/aliases")
async def get_my_aliases_my_aliases_get(
    result: schemas.ResponseGetMyAliasesMyAliasesGet,
) -> schemas.ResponseGetMyAliasesMyAliasesGet:
    """Get My Aliases

    For a user who is not an admin or a manager, list all the aliases she can see
    """
    return result


@client.get("/my/domains")
async def get_my_domains_my_domains_get(
    result: schemas.ResponseGetMyDomainsMyDomainsGet,
) -> schemas.ResponseGetMyDomainsMyDomainsGet:
    """Get My Domains

    For a user who is not an admin or a manager, list all the domains she can see
    """
    return result


@client.get("/my/mailboxes")
async def get_my_mailboxes_my_mailboxes_get(
    result: schemas.ResponseGetMyMailboxesMyMailboxesGet,
) -> schemas.ResponseGetMyMailboxesMyMailboxesGet:
    """Get My Mailboxes

    For a user who is not an admin or a manager, list all the mailboxes she can see
    """
    return result


@client.get("/my/resources")
async def get_my_resources_my_resources_get(
    result: schemas.VisibleResources,
) -> schemas.VisibleResources:
    """Get My Resources

    For a user who is not an admin or a manager, list all the aliases she can see
    """
    return result


@client.get(
    "/code/{code_string}",
    response_map={200: schemas.MailboxCode, 422: schemas.HTTPValidationError},
)
async def get_code_code(
    code_string: str, result: schemas.HTTPValidationError | schemas.MailboxCode
) -> schemas.HTTPValidationError | schemas.MailboxCode:
    """Get Code

    Get email related to a valid code
    """
    return result
