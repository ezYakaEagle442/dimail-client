from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StoreInfo")


@_attrs_define
class StoreInfo:
    """
    Attributes:
        name (str):
        host (str):
        transport (str):
        nb_mailboxes (int | Unset):  Default: 0.
        used_inodes (int | None | Unset):
        total_inodes (int | Unset):  Default: 0.
        available_inodes (int | Unset):  Default: 0.
        used_space (int | None | Unset):
        total_space (int | Unset):  Default: 0.
        available_space (int | Unset):  Default: 0.
    """

    name: str
    host: str
    transport: str
    nb_mailboxes: int | Unset = 0
    used_inodes: int | None | Unset = UNSET
    total_inodes: int | Unset = 0
    available_inodes: int | Unset = 0
    used_space: int | None | Unset = UNSET
    total_space: int | Unset = 0
    available_space: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        host = self.host

        transport = self.transport

        nb_mailboxes = self.nb_mailboxes

        used_inodes: int | None | Unset
        if isinstance(self.used_inodes, Unset):
            used_inodes = UNSET
        else:
            used_inodes = self.used_inodes

        total_inodes = self.total_inodes

        available_inodes = self.available_inodes

        used_space: int | None | Unset
        if isinstance(self.used_space, Unset):
            used_space = UNSET
        else:
            used_space = self.used_space

        total_space = self.total_space

        available_space = self.available_space

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "host": host,
                "transport": transport,
            }
        )
        if nb_mailboxes is not UNSET:
            field_dict["nb_mailboxes"] = nb_mailboxes
        if used_inodes is not UNSET:
            field_dict["used_inodes"] = used_inodes
        if total_inodes is not UNSET:
            field_dict["total_inodes"] = total_inodes
        if available_inodes is not UNSET:
            field_dict["available_inodes"] = available_inodes
        if used_space is not UNSET:
            field_dict["used_space"] = used_space
        if total_space is not UNSET:
            field_dict["total_space"] = total_space
        if available_space is not UNSET:
            field_dict["available_space"] = available_space

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        host = d.pop("host")

        transport = d.pop("transport")

        nb_mailboxes = d.pop("nb_mailboxes", UNSET)

        def _parse_used_inodes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        used_inodes = _parse_used_inodes(d.pop("used_inodes", UNSET))

        total_inodes = d.pop("total_inodes", UNSET)

        available_inodes = d.pop("available_inodes", UNSET)

        def _parse_used_space(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        used_space = _parse_used_space(d.pop("used_space", UNSET))

        total_space = d.pop("total_space", UNSET)

        available_space = d.pop("available_space", UNSET)

        store_info = cls(
            name=name,
            host=host,
            transport=transport,
            nb_mailboxes=nb_mailboxes,
            used_inodes=used_inodes,
            total_inodes=total_inodes,
            available_inodes=available_inodes,
            used_space=used_space,
            total_space=total_space,
            available_space=available_space,
        )

        store_info.additional_properties = d
        return store_info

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
