from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mailbox_storage import MailboxStorage
from ..types import UNSET, Unset

T = TypeVar("T", bound="MailboxInfo")


@_attrs_define
class MailboxInfo:
    """Technical informations about a mailbox, about its storage.


    Attributes:
        email (str):
        storage (MailboxStorage | Unset):
        store (None | str | Unset):
        imap_dir (bool | Unset):  Default: False.
        sieve_dir (bool | Unset):  Default: False.
        need_moving (bool | Unset):  Default: False.
        moving_away (bool | Unset):  Default: False.
    """

    email: str
    storage: MailboxStorage | Unset = UNSET
    store: None | str | Unset = UNSET
    imap_dir: bool | Unset = False
    sieve_dir: bool | Unset = False
    need_moving: bool | Unset = False
    moving_away: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        storage: str | Unset = UNSET
        if not isinstance(self.storage, Unset):
            storage = self.storage.value

        store: None | str | Unset
        if isinstance(self.store, Unset):
            store = UNSET
        else:
            store = self.store

        imap_dir = self.imap_dir

        sieve_dir = self.sieve_dir

        need_moving = self.need_moving

        moving_away = self.moving_away

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
            }
        )
        if storage is not UNSET:
            field_dict["storage"] = storage
        if store is not UNSET:
            field_dict["store"] = store
        if imap_dir is not UNSET:
            field_dict["imap_dir"] = imap_dir
        if sieve_dir is not UNSET:
            field_dict["sieve_dir"] = sieve_dir
        if need_moving is not UNSET:
            field_dict["need_moving"] = need_moving
        if moving_away is not UNSET:
            field_dict["moving_away"] = moving_away

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        _storage = d.pop("storage", UNSET)
        storage: MailboxStorage | Unset
        if isinstance(_storage, Unset):
            storage = UNSET
        else:
            storage = MailboxStorage(_storage)

        def _parse_store(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        store = _parse_store(d.pop("store", UNSET))

        imap_dir = d.pop("imap_dir", UNSET)

        sieve_dir = d.pop("sieve_dir", UNSET)

        need_moving = d.pop("need_moving", UNSET)

        moving_away = d.pop("moving_away", UNSET)

        mailbox_info = cls(
            email=email,
            storage=storage,
            store=store,
            imap_dir=imap_dir,
            sieve_dir=sieve_dir,
            need_moving=need_moving,
            moving_away=moving_away,
        )

        mailbox_info.additional_properties = d
        return mailbox_info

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
