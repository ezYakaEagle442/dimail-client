from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MailboxForcePassword")


@_attrs_define
class MailboxForcePassword:
    """Contains a (clear text) password for forcing a mailbox's password

    Attributes:
        password (None | str):
        save_password (bool | Unset):  Default: True.
        restore_password (bool | Unset):  Default: False.
    """

    password: None | str
    save_password: bool | Unset = True
    restore_password: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        password: None | str
        password = self.password

        save_password = self.save_password

        restore_password = self.restore_password

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "password": password,
            }
        )
        if save_password is not UNSET:
            field_dict["save_password"] = save_password
        if restore_password is not UNSET:
            field_dict["restore_password"] = restore_password

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_password(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        password = _parse_password(d.pop("password"))

        save_password = d.pop("save_password", UNSET)

        restore_password = d.pop("restore_password", UNSET)

        mailbox_force_password = cls(
            password=password,
            save_password=save_password,
            restore_password=restore_password,
        )

        mailbox_force_password.additional_properties = d
        return mailbox_force_password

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
