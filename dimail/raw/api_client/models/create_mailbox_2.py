from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mailbox_feature import MailboxFeature
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mailbox_extra import MailboxExtra


T = TypeVar("T", bound="CreateMailbox2")


@_attrs_define
class CreateMailbox2:
    """
    Attributes:
        features (list[MailboxFeature]):
        extras (MailboxExtra | None | Unset):
        additional_senders (list[str] | None | Unset):
        rate_limit (None | str | Unset):
        store (None | str | Unset):
        quota (None | str | Unset):
    """

    features: list[MailboxFeature]
    extras: MailboxExtra | None | Unset = UNSET
    additional_senders: list[str] | None | Unset = UNSET
    rate_limit: None | str | Unset = UNSET
    store: None | str | Unset = UNSET
    quota: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mailbox_extra import MailboxExtra

        features = []
        for features_item_data in self.features:
            features_item = features_item_data.value
            features.append(features_item)

        extras: dict[str, Any] | None | Unset
        if isinstance(self.extras, Unset):
            extras = UNSET
        elif isinstance(self.extras, MailboxExtra):
            extras = self.extras.to_dict()
        else:
            extras = self.extras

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
        field_dict.update(
            {
                "features": features,
            }
        )
        if extras is not UNSET:
            field_dict["extras"] = extras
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
        from ..models.mailbox_extra import MailboxExtra

        d = dict(src_dict)
        features = []
        _features = d.pop("features")
        for features_item_data in _features:
            features_item = MailboxFeature(features_item_data)

            features.append(features_item)

        def _parse_extras(data: object) -> MailboxExtra | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extras_type_0 = MailboxExtra.from_dict(data)

                return extras_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MailboxExtra | None | Unset, data)

        extras = _parse_extras(d.pop("extras", UNSET))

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

        create_mailbox_2 = cls(
            features=features,
            extras=extras,
            additional_senders=additional_senders,
            rate_limit=rate_limit,
            store=store,
            quota=quota,
        )

        create_mailbox_2.additional_properties = d
        return create_mailbox_2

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
