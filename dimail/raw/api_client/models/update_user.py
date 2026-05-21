from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateUser")


@_attrs_define
class UpdateUser:
    """UpdateUser model.

    Attributes:
        name (str): User name.
        password (str): User password.
        is_admin (bool): Admin flag.
        perms (list[str]): Global perms to add (begins with a +), to remove (begins with a -),
            or to set (no perm begins either with a + or a -)
        acls (list[str]): ACLs to add (begins with a +), to remove (begins with a -), or to
            set (no perm begins with a + or a -)
        identities (list[str]): Identities to add, remove or set (same +/- rule)

    Example:
        >>> user = UpdateUser(name="user", password="password", is_admin=False)
        >>> print(user.name)

        Attributes:
            password (None | str | Unset):
            is_admin (bool | None | Unset):
            perms (list[str] | None | Unset):
            acls (list[str] | None | Unset):
            identities (list[str] | None | Unset):
    """

    password: None | str | Unset = UNSET
    is_admin: bool | None | Unset = UNSET
    perms: list[str] | None | Unset = UNSET
    acls: list[str] | None | Unset = UNSET
    identities: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        is_admin: bool | None | Unset
        if isinstance(self.is_admin, Unset):
            is_admin = UNSET
        else:
            is_admin = self.is_admin

        perms: list[str] | None | Unset
        if isinstance(self.perms, Unset):
            perms = UNSET
        elif isinstance(self.perms, list):
            perms = self.perms

        else:
            perms = self.perms

        acls: list[str] | None | Unset
        if isinstance(self.acls, Unset):
            acls = UNSET
        elif isinstance(self.acls, list):
            acls = self.acls

        else:
            acls = self.acls

        identities: list[str] | None | Unset
        if isinstance(self.identities, Unset):
            identities = UNSET
        elif isinstance(self.identities, list):
            identities = self.identities

        else:
            identities = self.identities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if password is not UNSET:
            field_dict["password"] = password
        if is_admin is not UNSET:
            field_dict["is_admin"] = is_admin
        if perms is not UNSET:
            field_dict["perms"] = perms
        if acls is not UNSET:
            field_dict["acls"] = acls
        if identities is not UNSET:
            field_dict["identities"] = identities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("password", UNSET))

        def _parse_is_admin(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_admin = _parse_is_admin(d.pop("is_admin", UNSET))

        def _parse_perms(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                perms_type_0 = cast(list[str], data)

                return perms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        perms = _parse_perms(d.pop("perms", UNSET))

        def _parse_acls(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                acls_type_0 = cast(list[str], data)

                return acls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        acls = _parse_acls(d.pop("acls", UNSET))

        def _parse_identities(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                identities_type_0 = cast(list[str], data)

                return identities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        identities = _parse_identities(d.pop("identities", UNSET))

        update_user = cls(
            password=password,
            is_admin=is_admin,
            perms=perms,
            acls=acls,
            identities=identities,
        )

        update_user.additional_properties = d
        return update_user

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
