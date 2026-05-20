from __future__ import annotations

import inspect
import typing
import enum

import pydantic

class NotFound(pydantic.BaseModel):
    detail: str

class Address(pydantic.BaseModel):
    domain_name: "DomainName"
    user_name: "UserName"
    is_alias: typing.Optional[bool] = None
    is_mailbox: typing.Optional[bool] = None
    is_ox: typing.Optional[bool] = None
    ox_primary_email: typing.Optional[str | None] = None
    ox_senders: typing.Optional[list[str] | None] = None


class AddressName(pydantic.BaseModel):
    pass


class Alias(pydantic.BaseModel):
    username: str
    domain: str
    destination: str
    allow_to_send: typing.Optional[bool | None] = None


class AliasDest(pydantic.BaseModel):
    pass


class Allowed(pydantic.BaseModel):
    user: str
    domain: str


class ApiVersion(pydantic.BaseModel):
    version: str
    changelog: list[str]


class CheckContext(pydantic.BaseModel):
    cid: int
    name: str
    schema_name: str
    domains: list[str]


class CheckContexts(pydantic.BaseModel):
    contexts: list["CheckContext"]


class CrashInfo(pydantic.BaseModel):
    name: str
    size: int
    date: str


class CreateAlias(pydantic.BaseModel):
    user_name: "UserName"
    destination: "AliasDest"
    allow_to_send: typing.Optional[bool | None] = None
    description: typing.Optional[str | None] = None


class CreateDomain(pydantic.BaseModel):
    name: "DomainName"
    delivery: typing.Optional["Delivery"] = None
    features: list["DomainFeature"]
    webmail_domain: typing.Optional[str] = None
    imap_domain: typing.Optional[str] = None
    smtp_domain: typing.Optional[str] = None
    mx_name: typing.Optional["MXName"] = None
    context_id: typing.Optional[int | None] = None
    context_name: typing.Optional[str | None] = None
    transport: typing.Optional[typing.Union["Transport", None]] = None
    schema_name: typing.Optional[str | None] = None
    public_alias: typing.Optional[bool | None] = None
    public_alias_rules: typing.Optional[list[str] | None] = None
    webmail: typing.Optional[str | None] = None


class CreateIdentity(pydantic.BaseModel):
    proconnect: str
    email: "AddressName"
    password: str


class CreateMailbox(pydantic.BaseModel):
    given_name: str | None = pydantic.Field(alias="givenName")
    sur_name: str | None = pydantic.Field(alias="surName")
    display_name: str | None = pydantic.Field(alias="displayName")
    additional_senders: list[str] | None = pydantic.Field(alias="additionalSenders")
    rate_limit: str | None
    store: str | None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CreateMailbox2(pydantic.BaseModel):
    features: list["MailboxFeature"]
    extras: typing.Optional[typing.Union["MailboxExtra", None]] = None
    additional_senders: typing.Optional[list[str] | None] = pydantic.Field(
        default=None, alias="additionalSenders"
    )
    rate_limit: typing.Optional[str | None] = None
    store: typing.Optional[str | None] = None
    quota: typing.Optional[typing.Union["QuotaValue", None]] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CreateMailboxCode(pydantic.BaseModel):
    expires_in: int | None
    maxuse: int | None


class CreatePubAlias(pydantic.BaseModel):
    domain: "DomainName"
    destination: "AddressName"
    description: str


class CreateSecondary(pydantic.BaseModel):
    display_name: str | None = pydantic.Field(alias="displayName")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class CreateUser(pydantic.BaseModel):
    name: str
    password: str
    is_admin: bool
    perms: list[str]
    acls: typing.Optional[list[str]] = None
    identities: typing.Optional[list[str]] = None


class Delivery(str, enum.Enum):
    VIRTUAL = "virtual"
    ALIAS = "alias"
    RELAY = "relay"


class Domain(pydantic.BaseModel):
    name: str
    state: str
    valid: typing.Optional[bool] = None
    active: typing.Optional[bool] = None
    delivery: typing.Union["Delivery", str]
    features: list["DomainFeature"]
    webmail: typing.Optional[str | None] = None
    webmail_domain: typing.Optional[str | None] = None
    imap_domain: typing.Optional[str | None] = None
    smtp_domain: typing.Optional[str | None] = None
    mx_name: str
    context_name: typing.Optional[str | None] = None
    transport: typing.Optional[str | None] = None
    public_alias: typing.Optional[bool] = None
    public_alias_rules: typing.Optional[list[str]] = None
    domain_exist: typing.Optional["TestResult"] = None
    mx: typing.Optional["TestResult"] = None
    cname_imap: typing.Optional["TestResult"] = None
    cname_smtp: typing.Optional["TestResult"] = None
    cname_webmail: typing.Optional["TestResult"] = None
    spf: typing.Optional["TestResult"] = None
    dkim: typing.Optional["TestResult"] = None
    webmail_ok: typing.Optional["TestResult"] = None
    postfix: typing.Optional["TestResult"] = None
    ox: typing.Optional["TestResult"] = None
    cert: typing.Optional["TestResult"] = None


class DomainFeature(str, enum.Enum):
    WEBMAIL = "webmail"
    MAILBOX = "mailbox"
    ALIAS = "alias"
    MX = "mx"
    RELAY = "relay"


class DomainName(pydantic.BaseModel):
    pass


class HTTPValidationError(pydantic.BaseModel):
    detail: list["ValidationError"]


class ImportDomain(pydantic.BaseModel):
    moving_from: str
    moving_mailboxes: list["MovingMailbox"]
    moving_aliases: list["MovingAlias"]
    moving_senders: list["MovingSender"]
    moving_dkim: typing.Union["MovingDkim", None]


class Limit(pydantic.BaseModel):
    seconds: int
    emails: int


class MXName(pydantic.BaseModel):
    pass


class Mailbox(pydantic.BaseModel):
    type_: "MailboxType" = pydantic.Field(alias="type")
    status: "MailboxStatus"
    active: "MailboxActive"
    email: str
    given_name: typing.Optional[str | None] = pydantic.Field(
        default=None, alias="givenName"
    )
    sur_name: typing.Optional[str | None] = pydantic.Field(
        default=None, alias="surName"
    )
    display_name: typing.Optional[str | None] = pydantic.Field(
        default=None, alias="displayName"
    )
    additional_senders: list[str] = pydantic.Field(alias="additionalSenders")
    rate_limit: typing.Optional[str | None] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class Mailbox2(pydantic.BaseModel):
    type_: "MailboxType" = pydantic.Field(alias="type")
    active: "MailboxActive"
    email: str
    features: typing.Optional[list["MailboxFeature"] | None] = None
    extras: typing.Optional[typing.Union["MailboxExtra", None]] = None
    dirty_quirks: typing.Optional[dict[str, typing.Any] | None] = None
    additional_senders: list[str] = pydantic.Field(alias="additionalSenders")
    rate_limit: typing.Optional[str | None] = None
    quota: typing.Optional[typing.Union["QuotaValue", None]] = None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class MailboxActive(str, enum.Enum):
    YES = "yes"
    NO = "no"
    WAIT = "wait"
    UNKNOWN = "unknown"


class MailboxCode(pydantic.BaseModel):
    email: str
    code: str
    expires_at: int | None
    expires_in: int | None
    maxuse: int | None
    nbuse: int


class MailboxExtra(pydantic.BaseModel):
    ox: typing.Union["MailboxExtraOx", None]
    schedule: typing.Union["MailboxExtraSchedule", None]


class MailboxExtraOx(pydantic.BaseModel):
    given_name: str
    sur_name: str
    display_name: str


class MailboxExtraSchedule(pydantic.BaseModel):
    max: int


class MailboxFeature(str, enum.Enum):
    OX = "ox"
    SCHEDULE = "schedule"


class MailboxForcePassword(pydantic.BaseModel):
    password: str | None
    save_password: typing.Optional[bool] = None
    restore_password: typing.Optional[bool] = None


class MailboxInfo(pydantic.BaseModel):
    email: str
    storage: typing.Optional["MailboxStorage"] = None
    store: typing.Optional[str | None] = None
    imap_dir: typing.Optional[bool] = None
    sieve_dir: typing.Optional[bool] = None
    need_moving: typing.Optional[bool] = None
    moving_away: typing.Optional[bool] = None


class MailboxPassword(pydantic.BaseModel):
    password: str


class MailboxStatus(str, enum.Enum):
    OK = "ok"
    BROKEN = "broken"
    UNKNOWN = "unknown"


class MailboxStorage(str, enum.Enum):
    LOCAL = "local"
    PROXY = "proxy"
    UNKNOWN = "unknown"


class MailboxType(str, enum.Enum):
    ALIAS = "alias"
    MAILBOX = "mailbox"


class ModuleStatus(pydantic.BaseModel):
    status: bool
    detail: list[str]


class MovingAlias(pydantic.BaseModel):
    alias: str
    destination: str


class MovingDkim(pydantic.BaseModel):
    selector: str | None
    private: str | None
    public: str | None


class MovingMailbox(pydantic.BaseModel):
    username: str
    password: str
    active: str
    rate_limit: str | None


class MovingSender(pydantic.BaseModel):
    login: str
    sender: str


class NewMailbox(pydantic.BaseModel):
    email: str
    password: str


class OptionalDomainName(pydantic.BaseModel):
    pass


class OptionalMXName(pydantic.BaseModel):
    pass


class OptionalQuotaValue(pydantic.BaseModel):
    pass


class OptionalTransport(pydantic.BaseModel):
    pass


class PubAlias(pydantic.BaseModel):
    alias: str
    description: str


class QuotaValue(pydantic.BaseModel):
    pass


class RateLimit(pydantic.BaseModel):
    name: str
    limits: list["Limit"]


class SchemaName(pydantic.BaseModel):
    name: str


class Secondary(pydantic.BaseModel):
    domain_name: str
    user_name: str
    master_of: str
    display_name: typing.Optional[str | None] = pydantic.Field(
        default=None, alias="displayName"
    )

    model_config = pydantic.ConfigDict(populate_by_name=True)


class ServerLogs(pydantic.BaseModel):
    logs: list[str]


class ServerStatus(pydantic.BaseModel):
    remote_module: "ModuleStatus"
    certbot_module: "ModuleStatus"
    opendkim_module: "ModuleStatus"
    openxchange_module: "ModuleStatus"
    sql_api_module: "ModuleStatus"
    sql_dkim_module: "ModuleStatus"
    sql_imap_module: "ModuleStatus"
    sql_postfix_module: "ModuleStatus"
    business_module: "ModuleStatus"
    status: bool


class StoreInfo(pydantic.BaseModel):
    name: str
    host: str
    transport: str
    nb_mailboxes: typing.Optional[int] = None
    used_inodes: typing.Optional[int | None] = None
    total_inodes: typing.Optional[int] = None
    available_inodes: typing.Optional[int] = None
    used_space: typing.Optional[int | None] = None
    total_space: typing.Optional[int] = None
    available_space: typing.Optional[int] = None


class TechDomain(pydantic.BaseModel):
    tech_name: str
    host_name: str


class TestErr(pydantic.BaseModel):
    code: str
    detail: str


class TestResult(pydantic.BaseModel):
    ok: bool
    internal: bool
    errors: list["TestErr"]


class Token(pydantic.BaseModel):
    access_token: str
    token_type: str


class Transport(pydantic.BaseModel):
    pass


class UpdateAlias(pydantic.BaseModel):
    allow_to_send: bool | None
    description: str | None


class UpdateDatabase(pydantic.BaseModel):
    move_to: str


class UpdateDomain(pydantic.BaseModel):
    delivery: typing.Union["Delivery", None]
    transport: typing.Union["OptionalTransport", None]
    features: list[str] | None
    active: bool | None
    webmail_domain: typing.Union["OptionalDomainName", None]
    imap_domain: typing.Union["OptionalDomainName", None]
    smtp_domain: typing.Union["OptionalDomainName", None]
    mx_name: typing.Union["OptionalMXName", None]
    context_name: str | None
    schema_name: str | None
    public_alias: bool | None
    public_alias_rules: list[str] | None
    webmail: str | None


class UpdateMailbox(pydantic.BaseModel):
    domain: typing.Union["DomainName", None]
    user_name: typing.Union["UserName", None]
    given_name: str | None = pydantic.Field(alias="givenName")
    sur_name: str | None = pydantic.Field(alias="surName")
    display_name: str | None = pydantic.Field(alias="displayName")
    active: typing.Union["MailboxActive", None]
    additional_senders: list[str] | None = pydantic.Field(alias="additionalSenders")
    rate_limit: str | None
    store: str | None

    model_config = pydantic.ConfigDict(populate_by_name=True)


class UpdateMailbox2(pydantic.BaseModel):
    domain: typing.Union["DomainName", None]
    user_name: typing.Union["UserName", None]
    features: list[str] | None
    extras: typing.Union["UpdateMailboxExtra", None]
    active: typing.Union["MailboxActive", None]
    additional_senders: list[str] | None = pydantic.Field(alias="additionalSenders")
    rate_limit: str | None
    store: str | None
    quota: typing.Union["OptionalQuotaValue", None]

    model_config = pydantic.ConfigDict(populate_by_name=True)


class UpdateMailboxExtra(pydantic.BaseModel):
    ox: typing.Union["UpdateMailboxExtraOx", None]
    schedule: typing.Union["UpdateMailboxExtraSchedule", None]


class UpdateMailboxExtraOx(pydantic.BaseModel):
    given_name: str | None
    sur_name: str | None
    display_name: str | None


class UpdateMailboxExtraSchedule(pydantic.BaseModel):
    max: int


class UpdatePubAlias(pydantic.BaseModel):
    description: str


class UpdateUser(pydantic.BaseModel):
    password: str | None
    is_admin: bool | None
    perms: list[str] | None
    acls: list[str] | None
    identities: list[str] | None


class User(pydantic.BaseModel):
    name: str
    is_admin: bool
    uuid: str
    perms: list[str]
    acls: list[str]
    identities: list[str]


class UserName(pydantic.BaseModel):
    pass


class ValidationError(pydantic.BaseModel):
    loc: list[str | int]
    msg: str
    type_: str = pydantic.Field(alias="type")

    model_config = pydantic.ConfigDict(populate_by_name=True)


class VisibleResources(pydantic.BaseModel):
    aliases: list[str]
    domains: list[str]
    mailboxes: list[str]


ResponseGetUsersUsersGet = pydantic.RootModel[list[User]]
ResponseGetDomainsDomainsGet = pydantic.RootModel[list[Domain]]


class SpecDomainDomains200Response(pydantic.BaseModel):
    pass


ResponseGetAllowsAllowsGet = pydantic.RootModel[list[Allowed]]
ResponseGetIdentitiesDomainsDomainNameMailboxesUserNameIdentitiesGet = pydantic.RootModel[list[str]]
ResponseGetMailboxesDomainsDomainNameMailboxesGet = pydantic.RootModel[list[Mailbox]]


class PostIdentitiesDomains201Response(pydantic.BaseModel):
    pass


class ResponseCheckPasswordDomainsDomainNameMailboxesUserNameCheckPasswordPost(
    pydantic.BaseModel
):
    pass


ResponseGetMailboxesV2V2DomainsDomainNameMailboxesGet = pydantic.RootModel[list[Mailbox2]]
ResponseGetMastersDomainsDomainNameMailboxesUserNameMasterOfGet = pydantic.RootModel[list[Secondary]]
ResponseGetMasteredsDomainsDomainNameMailboxesUserNameMasteredByGet = pydantic.RootModel[list[Secondary]]
ResponseGetAliasDomainsDomainNameAliasesGet = pydantic.RootModel[list[Alias]]
ResponseGetAliasesAliasesGet = pydantic.RootModel[list[PubAlias]]
ResponseGetDomainsAliasesDomainsGet = pydantic.RootModel[list[str]]


class CheckContextsSystemCheckContextsPost200Response(pydantic.BaseModel):
    pass


class GetDisconnectSystemDisconnect200Response(pydantic.BaseModel):
    pass


ResponseGetMailboxesInfoSystemMailboxesInfoDomainNameGet = pydantic.RootModel[list[MailboxInfo]]
ResponseGetMailqueueSystemMailqueueDomainNameUserNameGet = pydantic.RootModel[list[str]]


class GetMoveMailboxSystemMoveMailbox200Response(pydantic.BaseModel):
    pass


ResponseGetRateLimitsSystemRateLimitsGet = pydantic.RootModel[list[RateLimit]]


class GetShutdownSystemShutdownGet200Response(pydantic.BaseModel):
    pass


ResponseGetStoresInfoSystemStoresInfoGet = pydantic.RootModel[list[StoreInfo]]


class ImportDomainSystemImportDomain200Response(pydantic.BaseModel):
    pass


class PatchDatabaseSystemDatabase200Response(pydantic.BaseModel):
    pass


ResponseGetCrashesLogsCrashesGet = pydantic.RootModel[list[CrashInfo]]


class ResponseChangePasswordWebhookChangepasswordPost(pydantic.BaseModel):
    pass


class GetDomainsPublicDomains200Response(pydantic.BaseModel):
    pass


ResponseGetIdentitiesIdentitiesGet = pydantic.RootModel[list[str]]


class PostIdentitiesIdentitiesPost201Response(pydantic.BaseModel):
    pass


ResponseGetMyAliasesMyAliasesGet = pydantic.RootModel[list[str]]
ResponseGetMyDomainsMyDomainsGet = pydantic.RootModel[list[str]]
ResponseGetMyMailboxesMyMailboxesGet = pydantic.RootModel[list[str]]


def get_subclasses_from_same_file() -> list[typing.Type[pydantic.BaseModel]]:
    """
    Due to how Python declares classes in a module,
    we need to update_forward_refs for all the schemas generated
    here in the situation where there are nested classes.
    """
    calling_frame = inspect.currentframe()
    if not calling_frame:
        return []
    else:
        calling_frame = calling_frame.f_back
    module = inspect.getmodule(calling_frame)

    subclasses = []
    for _, c in inspect.getmembers(module):
        if (
            inspect.isclass(c)
            and issubclass(c, pydantic.BaseModel)
            and c != pydantic.BaseModel
        ):
            subclasses.append(c)

    return subclasses


subclasses: list[typing.Type[pydantic.BaseModel]] = get_subclasses_from_same_file()
for c in subclasses:
    c.model_rebuild()
