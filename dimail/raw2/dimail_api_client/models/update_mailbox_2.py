from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mailbox_active import MailboxActive
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_mailbox_extra import UpdateMailboxExtra


T = TypeVar("T", bound="UpdateMailbox2")


@_attrs_define
class UpdateMailbox2:
    """
    Attributes:
        domain (None | str | Unset):
        user_name (None | str | Unset):
        features (list[str] | None | Unset):
        extras (None | Unset | UpdateMailboxExtra):
        active (MailboxActive | None | Unset):
        additional_senders (list[str] | None | Unset):
        rate_limit (None | str | Unset):
        store (None | str | Unset):
        quota (None | str | Unset):
    """

    domain: None | str | Unset = UNSET
    user_name: None | str | Unset = UNSET
    features: list[str] | None | Unset = UNSET
    extras: None | Unset | UpdateMailboxExtra = UNSET
    active: MailboxActive | None | Unset = UNSET
    additional_senders: list[str] | None | Unset = UNSET
    rate_limit: None | str | Unset = UNSET
    store: None | str | Unset = UNSET
    quota: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_mailbox_extra import UpdateMailboxExtra

        domain: None | str | Unset
        if isinstance(self.domain, Unset):
            domain = UNSET
        else:
            domain = self.domain

        user_name: None | str | Unset
        if isinstance(self.user_name, Unset):
            user_name = UNSET
        else:
            user_name = self.user_name

        features: list[str] | None | Unset
        if isinstance(self.features, Unset):
            features = UNSET
        elif isinstance(self.features, list):
            features = self.features

        else:
            features = self.features

        extras: dict[str, Any] | None | Unset
        if isinstance(self.extras, Unset):
            extras = UNSET
        elif isinstance(self.extras, UpdateMailboxExtra):
            extras = self.extras.to_dict()
        else:
            extras = self.extras

        active: None | str | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        elif isinstance(self.active, MailboxActive):
            active = self.active.value
        else:
            active = self.active

        additional_senders: list[str] | None | Unset
        if isinstance(self.additional_senders, Unset):
            additional_senders = UNSET
        elif isinstance(self.additional_senders, list):
            additional_senders = self.additional_senders

        else:
            additional_senders = self.additional_senders

        rate_limit: None | str | Unset
        if isinstance(self.rate_limit, Unset):
            rate_limit = UNSET
        else:
            rate_limit = self.rate_limit

        store: None | str | Unset
        if isinstance(self.store, Unset):
            store = UNSET
        else:
            store = self.store

        quota: None | str | Unset
        if isinstance(self.quota, Unset):
            quota = UNSET
        else:
            quota = self.quota

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if domain is not UNSET:
            field_dict["domain"] = domain
        if user_name is not UNSET:
            field_dict["user_name"] = user_name
        if features is not UNSET:
            field_dict["features"] = features
        if extras is not UNSET:
            field_dict["extras"] = extras
        if active is not UNSET:
            field_dict["active"] = active
        if additional_senders is not UNSET:
            field_dict["additionalSenders"] = additional_senders
        if rate_limit is not UNSET:
            field_dict["rate_limit"] = rate_limit
        if store is not UNSET:
            field_dict["store"] = store
        if quota is not UNSET:
            field_dict["quota"] = quota

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_mailbox_extra import UpdateMailboxExtra

        d = dict(src_dict)

        def _parse_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain = _parse_domain(d.pop("domain", UNSET))

        def _parse_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_name = _parse_user_name(d.pop("user_name", UNSET))

        def _parse_features(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                features_type_0 = cast(list[str], data)

                return features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        features = _parse_features(d.pop("features", UNSET))

        def _parse_extras(data: object) -> None | Unset | UpdateMailboxExtra:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extras_type_0 = UpdateMailboxExtra.from_dict(data)

                return extras_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateMailboxExtra, data)

        extras = _parse_extras(d.pop("extras", UNSET))

        def _parse_active(data: object) -> MailboxActive | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                active_type_0 = MailboxActive(data)

                return active_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MailboxActive | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        def _parse_additional_senders(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                additional_senders_type_0 = cast(list[str], data)

                return additional_senders_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        additional_senders = _parse_additional_senders(d.pop("additionalSenders", UNSET))

        def _parse_rate_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_limit = _parse_rate_limit(d.pop("rate_limit", UNSET))

        def _parse_store(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        store = _parse_store(d.pop("store", UNSET))

        def _parse_quota(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quota = _parse_quota(d.pop("quota", UNSET))

        update_mailbox_2 = cls(
            domain=domain,
            user_name=user_name,
            features=features,
            extras=extras,
            active=active,
            additional_senders=additional_senders,
            rate_limit=rate_limit,
            store=store,
            quota=quota,
        )

        update_mailbox_2.additional_properties = d
        return update_mailbox_2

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
