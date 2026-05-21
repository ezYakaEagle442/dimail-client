from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mailbox_active import MailboxActive
from ..models.mailbox_status import MailboxStatus
from ..models.mailbox_type import MailboxType
from ..types import UNSET, Unset

T = TypeVar("T", bound="Mailbox")


@_attrs_define
class Mailbox:
    """Model for a mailbox, as an answer (typicaly to a GET), old version


    Attributes:
        type_ (MailboxType): Enum class that represents the type of the mailbox.

            The mailbox can be either an alias or a mailbox.

            Attributes:
                Alias: The mailbox is an alias.
                Mailbox: The mailbox is a mailbox.
        status (MailboxStatus): Enum class that represents the status of the mailbox.

            The mailbox can be in different states, such as OK, Broken, or Unknown.

            Attributes:
                OK: The mailbox is OK.
                Broken: The mailbox is broken.
                Unknown: The mailbox is unknown
                Disabled: The mailbox is disabled
        active (MailboxActive): Mailbox status as seen by fdovecot (is it active or not).

            The possible values are 'yes' and 'no'. When active is 'no', the mailbox
            cannot receive e-mails, and the user cannot connect to his mailbox, neither on
            IMAP or on Webmail.

            Attributes:
                Yes: the mailbox is active.
                No: the mailbox is not active.
        email (str):
        additional_senders (list[str]):
        given_name (None | str | Unset):
        sur_name (None | str | Unset):
        display_name (None | str | Unset):
        rate_limit (None | str | Unset):
    """

    type_: MailboxType
    status: MailboxStatus
    active: MailboxActive
    email: str
    additional_senders: list[str]
    given_name: None | str | Unset = UNSET
    sur_name: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    rate_limit: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        status = self.status.value

        active = self.active.value

        email = self.email

        additional_senders = self.additional_senders

        given_name: None | str | Unset
        if isinstance(self.given_name, Unset):
            given_name = UNSET
        else:
            given_name = self.given_name

        sur_name: None | str | Unset
        if isinstance(self.sur_name, Unset):
            sur_name = UNSET
        else:
            sur_name = self.sur_name

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        rate_limit: None | str | Unset
        if isinstance(self.rate_limit, Unset):
            rate_limit = UNSET
        else:
            rate_limit = self.rate_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "status": status,
                "active": active,
                "email": email,
                "additionalSenders": additional_senders,
            }
        )
        if given_name is not UNSET:
            field_dict["givenName"] = given_name
        if sur_name is not UNSET:
            field_dict["surName"] = sur_name
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if rate_limit is not UNSET:
            field_dict["rate_limit"] = rate_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = MailboxType(d.pop("type"))

        status = MailboxStatus(d.pop("status"))

        active = MailboxActive(d.pop("active"))

        email = d.pop("email")

        additional_senders = cast(list[str], d.pop("additionalSenders"))

        def _parse_given_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        given_name = _parse_given_name(d.pop("givenName", UNSET))

        def _parse_sur_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sur_name = _parse_sur_name(d.pop("surName", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        def _parse_rate_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_limit = _parse_rate_limit(d.pop("rate_limit", UNSET))

        mailbox = cls(
            type_=type_,
            status=status,
            active=active,
            email=email,
            additional_senders=additional_senders,
            given_name=given_name,
            sur_name=sur_name,
            display_name=display_name,
            rate_limit=rate_limit,
        )

        mailbox.additional_properties = d
        return mailbox

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
