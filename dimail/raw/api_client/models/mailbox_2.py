from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mailbox_active import MailboxActive
from ..models.mailbox_feature import MailboxFeature
from ..models.mailbox_type import MailboxType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mailbox_2_dirty_quirks_type_0 import Mailbox2DirtyQuirksType0
    from ..models.mailbox_extra import MailboxExtra


T = TypeVar("T", bound="Mailbox2")


@_attrs_define
class Mailbox2:
    """Model for a mailbox, as an answer (typicaly to a GET)


    Attributes:
        type_ (MailboxType): Enum class that represents the type of the mailbox.

            The mailbox can be either an alias or a mailbox.

            Attributes:
                Alias: The mailbox is an alias.
                Mailbox: The mailbox is a mailbox.
        active (MailboxActive): Mailbox status as seen by fdovecot (is it active or not).

            The possible values are 'yes' and 'no'. When active is 'no', the mailbox
            cannot receive e-mails, and the user cannot connect to his mailbox, neither on
            IMAP or on Webmail.

            Attributes:
                Yes: the mailbox is active.
                No: the mailbox is not active.
        email (str):
        additional_senders (list[str]):
        features (list[MailboxFeature] | None | Unset):
        extras (MailboxExtra | None | Unset):
        dirty_quirks (Mailbox2DirtyQuirksType0 | None | Unset):
        rate_limit (None | str | Unset):
        quota (None | str | Unset):
    """

    type_: MailboxType
    active: MailboxActive
    email: str
    additional_senders: list[str]
    features: list[MailboxFeature] | None | Unset = UNSET
    extras: MailboxExtra | None | Unset = UNSET
    dirty_quirks: Mailbox2DirtyQuirksType0 | None | Unset = UNSET
    rate_limit: None | str | Unset = UNSET
    quota: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mailbox_2_dirty_quirks_type_0 import Mailbox2DirtyQuirksType0
        from ..models.mailbox_extra import MailboxExtra

        type_ = self.type_.value

        active = self.active.value

        email = self.email

        additional_senders = self.additional_senders

        features: list[str] | None | Unset
        if isinstance(self.features, Unset):
            features = UNSET
        elif isinstance(self.features, list):
            features = []
            for features_type_0_item_data in self.features:
                features_type_0_item = features_type_0_item_data.value
                features.append(features_type_0_item)

        else:
            features = self.features

        extras: dict[str, Any] | None | Unset
        if isinstance(self.extras, Unset):
            extras = UNSET
        elif isinstance(self.extras, MailboxExtra):
            extras = self.extras.to_dict()
        else:
            extras = self.extras

        dirty_quirks: dict[str, Any] | None | Unset
        if isinstance(self.dirty_quirks, Unset):
            dirty_quirks = UNSET
        elif isinstance(self.dirty_quirks, Mailbox2DirtyQuirksType0):
            dirty_quirks = self.dirty_quirks.to_dict()
        else:
            dirty_quirks = self.dirty_quirks

        rate_limit: None | str | Unset
        if isinstance(self.rate_limit, Unset):
            rate_limit = UNSET
        else:
            rate_limit = self.rate_limit

        quota: None | str | Unset
        if isinstance(self.quota, Unset):
            quota = UNSET
        else:
            quota = self.quota

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "active": active,
                "email": email,
                "additionalSenders": additional_senders,
            }
        )
        if features is not UNSET:
            field_dict["features"] = features
        if extras is not UNSET:
            field_dict["extras"] = extras
        if dirty_quirks is not UNSET:
            field_dict["dirty_quirks"] = dirty_quirks
        if rate_limit is not UNSET:
            field_dict["rate_limit"] = rate_limit
        if quota is not UNSET:
            field_dict["quota"] = quota

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mailbox_2_dirty_quirks_type_0 import Mailbox2DirtyQuirksType0
        from ..models.mailbox_extra import MailboxExtra

        d = dict(src_dict)
        type_ = MailboxType(d.pop("type"))

        active = MailboxActive(d.pop("active"))

        email = d.pop("email")

        additional_senders = cast(list[str], d.pop("additionalSenders"))

        def _parse_features(data: object) -> list[MailboxFeature] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                features_type_0 = []
                _features_type_0 = data
                for features_type_0_item_data in _features_type_0:
                    features_type_0_item = MailboxFeature(features_type_0_item_data)

                    features_type_0.append(features_type_0_item)

                return features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MailboxFeature] | None | Unset, data)

        features = _parse_features(d.pop("features", UNSET))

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

        def _parse_dirty_quirks(data: object) -> Mailbox2DirtyQuirksType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dirty_quirks_type_0 = Mailbox2DirtyQuirksType0.from_dict(data)

                return dirty_quirks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Mailbox2DirtyQuirksType0 | None | Unset, data)

        dirty_quirks = _parse_dirty_quirks(d.pop("dirty_quirks", UNSET))

        def _parse_rate_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_limit = _parse_rate_limit(d.pop("rate_limit", UNSET))

        def _parse_quota(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quota = _parse_quota(d.pop("quota", UNSET))

        mailbox_2 = cls(
            type_=type_,
            active=active,
            email=email,
            additional_senders=additional_senders,
            features=features,
            extras=extras,
            dirty_quirks=dirty_quirks,
            rate_limit=rate_limit,
            quota=quota,
        )

        mailbox_2.additional_properties = d
        return mailbox_2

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
