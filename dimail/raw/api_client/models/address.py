from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Address")


@_attrs_define
class Address:
    """
    Attributes:
        domain_name (str):
        user_name (str):
        is_alias (bool | Unset):  Default: False.
        is_mailbox (bool | Unset):  Default: False.
        is_forward (bool | Unset):  Default: False.
        is_ox (bool | Unset):  Default: False.
        ox_primary_email (None | str | Unset):
        ox_senders (list[str] | None | Unset):
    """

    domain_name: str
    user_name: str
    is_alias: bool | Unset = False
    is_mailbox: bool | Unset = False
    is_forward: bool | Unset = False
    is_ox: bool | Unset = False
    ox_primary_email: None | str | Unset = UNSET
    ox_senders: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        domain_name = self.domain_name

        user_name = self.user_name

        is_alias = self.is_alias

        is_mailbox = self.is_mailbox

        is_forward = self.is_forward

        is_ox = self.is_ox

        ox_primary_email: None | str | Unset
        if isinstance(self.ox_primary_email, Unset):
            ox_primary_email = UNSET
        else:
            ox_primary_email = self.ox_primary_email

        ox_senders: list[str] | None | Unset
        if isinstance(self.ox_senders, Unset):
            ox_senders = UNSET
        elif isinstance(self.ox_senders, list):
            ox_senders = self.ox_senders

        else:
            ox_senders = self.ox_senders

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "domain_name": domain_name,
                "user_name": user_name,
            }
        )
        if is_alias is not UNSET:
            field_dict["is_alias"] = is_alias
        if is_mailbox is not UNSET:
            field_dict["is_mailbox"] = is_mailbox
        if is_forward is not UNSET:
            field_dict["is_forward"] = is_forward
        if is_ox is not UNSET:
            field_dict["is_ox"] = is_ox
        if ox_primary_email is not UNSET:
            field_dict["ox_primary_email"] = ox_primary_email
        if ox_senders is not UNSET:
            field_dict["ox_senders"] = ox_senders

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domain_name = d.pop("domain_name")

        user_name = d.pop("user_name")

        is_alias = d.pop("is_alias", UNSET)

        is_mailbox = d.pop("is_mailbox", UNSET)

        is_forward = d.pop("is_forward", UNSET)

        is_ox = d.pop("is_ox", UNSET)

        def _parse_ox_primary_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ox_primary_email = _parse_ox_primary_email(d.pop("ox_primary_email", UNSET))

        def _parse_ox_senders(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ox_senders_type_0 = cast(list[str], data)

                return ox_senders_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        ox_senders = _parse_ox_senders(d.pop("ox_senders", UNSET))

        address = cls(
            domain_name=domain_name,
            user_name=user_name,
            is_alias=is_alias,
            is_mailbox=is_mailbox,
            is_forward=is_forward,
            is_ox=is_ox,
            ox_primary_email=ox_primary_email,
            ox_senders=ox_senders,
        )

        address.additional_properties = d
        return address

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
