from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.delivery import Delivery
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateDomain")


@_attrs_define
class UpdateDomain:
    """
    Attributes:
        delivery (Delivery | None | Unset):
        transport (None | str | Unset):
        features (list[str] | None | Unset):
        active (bool | None | Unset):
        webmail_domain (None | str | Unset):
        imap_domain (None | str | Unset):
        smtp_domain (None | str | Unset):
        mx_name (None | str | Unset):
        context_name (None | str | Unset):
        schema_name (None | str | Unset):
        public_alias (bool | None | Unset):
        public_alias_rules (list[str] | None | Unset):
        webmail (None | str | Unset):
        store_name (None | str | Unset):
    """

    delivery: Delivery | None | Unset = UNSET
    transport: None | str | Unset = UNSET
    features: list[str] | None | Unset = UNSET
    active: bool | None | Unset = UNSET
    webmail_domain: None | str | Unset = UNSET
    imap_domain: None | str | Unset = UNSET
    smtp_domain: None | str | Unset = UNSET
    mx_name: None | str | Unset = UNSET
    context_name: None | str | Unset = UNSET
    schema_name: None | str | Unset = UNSET
    public_alias: bool | None | Unset = UNSET
    public_alias_rules: list[str] | None | Unset = UNSET
    webmail: None | str | Unset = UNSET
    store_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivery: None | str | Unset
        if isinstance(self.delivery, Unset):
            delivery = UNSET
        elif isinstance(self.delivery, Delivery):
            delivery = self.delivery.value
        else:
            delivery = self.delivery

        transport: None | str | Unset
        if isinstance(self.transport, Unset):
            transport = UNSET
        else:
            transport = self.transport

        features: list[str] | None | Unset
        if isinstance(self.features, Unset):
            features = UNSET
        elif isinstance(self.features, list):
            features = self.features

        else:
            features = self.features

        active: bool | None | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        else:
            active = self.active

        webmail_domain: None | str | Unset
        if isinstance(self.webmail_domain, Unset):
            webmail_domain = UNSET
        else:
            webmail_domain = self.webmail_domain

        imap_domain: None | str | Unset
        if isinstance(self.imap_domain, Unset):
            imap_domain = UNSET
        else:
            imap_domain = self.imap_domain

        smtp_domain: None | str | Unset
        if isinstance(self.smtp_domain, Unset):
            smtp_domain = UNSET
        else:
            smtp_domain = self.smtp_domain

        mx_name: None | str | Unset
        if isinstance(self.mx_name, Unset):
            mx_name = UNSET
        else:
            mx_name = self.mx_name

        context_name: None | str | Unset
        if isinstance(self.context_name, Unset):
            context_name = UNSET
        else:
            context_name = self.context_name

        schema_name: None | str | Unset
        if isinstance(self.schema_name, Unset):
            schema_name = UNSET
        else:
            schema_name = self.schema_name

        public_alias: bool | None | Unset
        if isinstance(self.public_alias, Unset):
            public_alias = UNSET
        else:
            public_alias = self.public_alias

        public_alias_rules: list[str] | None | Unset
        if isinstance(self.public_alias_rules, Unset):
            public_alias_rules = UNSET
        elif isinstance(self.public_alias_rules, list):
            public_alias_rules = self.public_alias_rules

        else:
            public_alias_rules = self.public_alias_rules

        webmail: None | str | Unset
        if isinstance(self.webmail, Unset):
            webmail = UNSET
        else:
            webmail = self.webmail

        store_name: None | str | Unset
        if isinstance(self.store_name, Unset):
            store_name = UNSET
        else:
            store_name = self.store_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if delivery is not UNSET:
            field_dict["delivery"] = delivery
        if transport is not UNSET:
            field_dict["transport"] = transport
        if features is not UNSET:
            field_dict["features"] = features
        if active is not UNSET:
            field_dict["active"] = active
        if webmail_domain is not UNSET:
            field_dict["webmail_domain"] = webmail_domain
        if imap_domain is not UNSET:
            field_dict["imap_domain"] = imap_domain
        if smtp_domain is not UNSET:
            field_dict["smtp_domain"] = smtp_domain
        if mx_name is not UNSET:
            field_dict["mx_name"] = mx_name
        if context_name is not UNSET:
            field_dict["context_name"] = context_name
        if schema_name is not UNSET:
            field_dict["schema_name"] = schema_name
        if public_alias is not UNSET:
            field_dict["public_alias"] = public_alias
        if public_alias_rules is not UNSET:
            field_dict["public_alias_rules"] = public_alias_rules
        if webmail is not UNSET:
            field_dict["webmail"] = webmail
        if store_name is not UNSET:
            field_dict["store_name"] = store_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_delivery(data: object) -> Delivery | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_type_0 = Delivery(data)

                return delivery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Delivery | None | Unset, data)

        delivery = _parse_delivery(d.pop("delivery", UNSET))

        def _parse_transport(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transport = _parse_transport(d.pop("transport", UNSET))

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

        def _parse_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        def _parse_webmail_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webmail_domain = _parse_webmail_domain(d.pop("webmail_domain", UNSET))

        def _parse_imap_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        imap_domain = _parse_imap_domain(d.pop("imap_domain", UNSET))

        def _parse_smtp_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        smtp_domain = _parse_smtp_domain(d.pop("smtp_domain", UNSET))

        def _parse_mx_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mx_name = _parse_mx_name(d.pop("mx_name", UNSET))

        def _parse_context_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        context_name = _parse_context_name(d.pop("context_name", UNSET))

        def _parse_schema_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schema_name = _parse_schema_name(d.pop("schema_name", UNSET))

        def _parse_public_alias(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        public_alias = _parse_public_alias(d.pop("public_alias", UNSET))

        def _parse_public_alias_rules(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                public_alias_rules_type_0 = cast(list[str], data)

                return public_alias_rules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        public_alias_rules = _parse_public_alias_rules(d.pop("public_alias_rules", UNSET))

        def _parse_webmail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webmail = _parse_webmail(d.pop("webmail", UNSET))

        def _parse_store_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        store_name = _parse_store_name(d.pop("store_name", UNSET))

        update_domain = cls(
            delivery=delivery,
            transport=transport,
            features=features,
            active=active,
            webmail_domain=webmail_domain,
            imap_domain=imap_domain,
            smtp_domain=smtp_domain,
            mx_name=mx_name,
            context_name=context_name,
            schema_name=schema_name,
            public_alias=public_alias,
            public_alias_rules=public_alias_rules,
            webmail=webmail,
            store_name=store_name,
        )

        update_domain.additional_properties = d
        return update_domain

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
