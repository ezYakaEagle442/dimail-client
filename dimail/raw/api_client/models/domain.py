from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.delivery import Delivery
from ..models.domain_feature import DomainFeature
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_result import TestResult


T = TypeVar("T", bound="Domain")


@_attrs_define
class Domain:
    """Domain model. Contains the results of the sanity checks that may have
    been performed on the domain.

    Attributes:
        name (str): Domain name.
        state (str): may be:
            "new" (not tested yet)
            "ok" (domain is valid, tests were good)
            "broken" (errors where found during tests)
        valid (bool): says the tests have gone fine.

        delivery (str): enums.Delivery mode for the domain, one of 'relay', 'virutal' or 'alias'
        features (list[enums.DomainFeature]): List of features.
        webmail_domain (str): Webmail domain.
        imap_domain (str): IMAP domain.
        smtp_domain (str): SMTP domain.
        context_name (str): Context name.
        transport (str): Default transport when delivery=relay

    Attributes giving informations on the various tests (ok, and/or a list of errors):
        domain_exist: fails if the domain does not exist
        mx: fails if there is no MX record or it is not the right value
        cname_imap: fails if there is no "imap" CNAME
        cname_smtp: fails if there is no "smtp" CNAME
        cname_webmail: fails if there is no "webmail" CNAME
        spf: fails if there is no SPF record or not a correct one
        dkim: fails if there is no DKIM record or not a correct one

    Example:
        >>> domain = Domain(name="example.com",
        >>>               features=[enums.DomainFeature.Mailbox],
        >>>               webmail_domain="webmail.example.com",
        >>>               imap_domain="imap.example.com",
        >>>               smtp_domain="smtp.example.com",
        >>>               context_name="example")
        >>> print(domain.name)

        Attributes:
            name (str):
            state (str):
            delivery (Delivery | str):
            features (list[DomainFeature]):
            mx_name (str):
            valid (bool | Unset):  Default: True.
            active (bool | Unset):  Default: False.
            webmail (None | str | Unset):
            webmail_domain (None | str | Unset):
            imap_domain (None | str | Unset):
            smtp_domain (None | str | Unset):
            context_name (None | str | Unset):
            transport (None | str | Unset):
            public_alias (bool | Unset):  Default: False.
            public_alias_rules (list[str] | Unset):
            store_name (None | str | Unset):
            domain_exist (TestResult | Unset):
            mx (TestResult | Unset):
            cname_imap (TestResult | Unset):
            cname_smtp (TestResult | Unset):
            cname_webmail (TestResult | Unset):
            spf (TestResult | Unset):
            dkim (TestResult | Unset):
            webmail_ok (TestResult | Unset):
            postfix (TestResult | Unset):
            ox (TestResult | Unset):
            cert (TestResult | Unset):
    """

    name: str
    state: str
    delivery: Delivery | str
    features: list[DomainFeature]
    mx_name: str
    valid: bool | Unset = True
    active: bool | Unset = False
    webmail: None | str | Unset = UNSET
    webmail_domain: None | str | Unset = UNSET
    imap_domain: None | str | Unset = UNSET
    smtp_domain: None | str | Unset = UNSET
    context_name: None | str | Unset = UNSET
    transport: None | str | Unset = UNSET
    public_alias: bool | Unset = False
    public_alias_rules: list[str] | Unset = UNSET
    store_name: None | str | Unset = UNSET
    domain_exist: TestResult | Unset = UNSET
    mx: TestResult | Unset = UNSET
    cname_imap: TestResult | Unset = UNSET
    cname_smtp: TestResult | Unset = UNSET
    cname_webmail: TestResult | Unset = UNSET
    spf: TestResult | Unset = UNSET
    dkim: TestResult | Unset = UNSET
    webmail_ok: TestResult | Unset = UNSET
    postfix: TestResult | Unset = UNSET
    ox: TestResult | Unset = UNSET
    cert: TestResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        state = self.state

        delivery: str
        if isinstance(self.delivery, Delivery):
            delivery = self.delivery.value
        else:
            delivery = self.delivery

        features = []
        for features_item_data in self.features:
            features_item = features_item_data.value
            features.append(features_item)

        mx_name = self.mx_name

        valid = self.valid

        active = self.active

        webmail: None | str | Unset
        if isinstance(self.webmail, Unset):
            webmail = UNSET
        else:
            webmail = self.webmail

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

        context_name: None | str | Unset
        if isinstance(self.context_name, Unset):
            context_name = UNSET
        else:
            context_name = self.context_name

        transport: None | str | Unset
        if isinstance(self.transport, Unset):
            transport = UNSET
        else:
            transport = self.transport

        public_alias = self.public_alias

        public_alias_rules: list[str] | Unset = UNSET
        if not isinstance(self.public_alias_rules, Unset):
            public_alias_rules = self.public_alias_rules

        store_name: None | str | Unset
        if isinstance(self.store_name, Unset):
            store_name = UNSET
        else:
            store_name = self.store_name

        domain_exist: dict[str, Any] | Unset = UNSET
        if not isinstance(self.domain_exist, Unset):
            domain_exist = self.domain_exist.to_dict()

        mx: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mx, Unset):
            mx = self.mx.to_dict()

        cname_imap: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cname_imap, Unset):
            cname_imap = self.cname_imap.to_dict()

        cname_smtp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cname_smtp, Unset):
            cname_smtp = self.cname_smtp.to_dict()

        cname_webmail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cname_webmail, Unset):
            cname_webmail = self.cname_webmail.to_dict()

        spf: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spf, Unset):
            spf = self.spf.to_dict()

        dkim: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dkim, Unset):
            dkim = self.dkim.to_dict()

        webmail_ok: dict[str, Any] | Unset = UNSET
        if not isinstance(self.webmail_ok, Unset):
            webmail_ok = self.webmail_ok.to_dict()

        postfix: dict[str, Any] | Unset = UNSET
        if not isinstance(self.postfix, Unset):
            postfix = self.postfix.to_dict()

        ox: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ox, Unset):
            ox = self.ox.to_dict()

        cert: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cert, Unset):
            cert = self.cert.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "state": state,
                "delivery": delivery,
                "features": features,
                "mx_name": mx_name,
            }
        )
        if valid is not UNSET:
            field_dict["valid"] = valid
        if active is not UNSET:
            field_dict["active"] = active
        if webmail is not UNSET:
            field_dict["webmail"] = webmail
        if webmail_domain is not UNSET:
            field_dict["webmail_domain"] = webmail_domain
        if imap_domain is not UNSET:
            field_dict["imap_domain"] = imap_domain
        if smtp_domain is not UNSET:
            field_dict["smtp_domain"] = smtp_domain
        if context_name is not UNSET:
            field_dict["context_name"] = context_name
        if transport is not UNSET:
            field_dict["transport"] = transport
        if public_alias is not UNSET:
            field_dict["public_alias"] = public_alias
        if public_alias_rules is not UNSET:
            field_dict["public_alias_rules"] = public_alias_rules
        if store_name is not UNSET:
            field_dict["store_name"] = store_name
        if domain_exist is not UNSET:
            field_dict["domain_exist"] = domain_exist
        if mx is not UNSET:
            field_dict["mx"] = mx
        if cname_imap is not UNSET:
            field_dict["cname_imap"] = cname_imap
        if cname_smtp is not UNSET:
            field_dict["cname_smtp"] = cname_smtp
        if cname_webmail is not UNSET:
            field_dict["cname_webmail"] = cname_webmail
        if spf is not UNSET:
            field_dict["spf"] = spf
        if dkim is not UNSET:
            field_dict["dkim"] = dkim
        if webmail_ok is not UNSET:
            field_dict["webmail_ok"] = webmail_ok
        if postfix is not UNSET:
            field_dict["postfix"] = postfix
        if ox is not UNSET:
            field_dict["ox"] = ox
        if cert is not UNSET:
            field_dict["cert"] = cert

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_result import TestResult

        d = dict(src_dict)
        name = d.pop("name")

        state = d.pop("state")

        def _parse_delivery(data: object) -> Delivery | str:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_type_0 = Delivery(data)

                return delivery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Delivery | str, data)

        delivery = _parse_delivery(d.pop("delivery"))

        features = []
        _features = d.pop("features")
        for features_item_data in _features:
            features_item = DomainFeature(features_item_data)

            features.append(features_item)

        mx_name = d.pop("mx_name")

        valid = d.pop("valid", UNSET)

        active = d.pop("active", UNSET)

        def _parse_webmail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webmail = _parse_webmail(d.pop("webmail", UNSET))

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

        def _parse_context_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        context_name = _parse_context_name(d.pop("context_name", UNSET))

        def _parse_transport(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transport = _parse_transport(d.pop("transport", UNSET))

        public_alias = d.pop("public_alias", UNSET)

        public_alias_rules = cast(list[str], d.pop("public_alias_rules", UNSET))

        def _parse_store_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        store_name = _parse_store_name(d.pop("store_name", UNSET))

        _domain_exist = d.pop("domain_exist", UNSET)
        domain_exist: TestResult | Unset
        if isinstance(_domain_exist, Unset):
            domain_exist = UNSET
        else:
            domain_exist = TestResult.from_dict(_domain_exist)

        _mx = d.pop("mx", UNSET)
        mx: TestResult | Unset
        if isinstance(_mx, Unset):
            mx = UNSET
        else:
            mx = TestResult.from_dict(_mx)

        _cname_imap = d.pop("cname_imap", UNSET)
        cname_imap: TestResult | Unset
        if isinstance(_cname_imap, Unset):
            cname_imap = UNSET
        else:
            cname_imap = TestResult.from_dict(_cname_imap)

        _cname_smtp = d.pop("cname_smtp", UNSET)
        cname_smtp: TestResult | Unset
        if isinstance(_cname_smtp, Unset):
            cname_smtp = UNSET
        else:
            cname_smtp = TestResult.from_dict(_cname_smtp)

        _cname_webmail = d.pop("cname_webmail", UNSET)
        cname_webmail: TestResult | Unset
        if isinstance(_cname_webmail, Unset):
            cname_webmail = UNSET
        else:
            cname_webmail = TestResult.from_dict(_cname_webmail)

        _spf = d.pop("spf", UNSET)
        spf: TestResult | Unset
        if isinstance(_spf, Unset):
            spf = UNSET
        else:
            spf = TestResult.from_dict(_spf)

        _dkim = d.pop("dkim", UNSET)
        dkim: TestResult | Unset
        if isinstance(_dkim, Unset):
            dkim = UNSET
        else:
            dkim = TestResult.from_dict(_dkim)

        _webmail_ok = d.pop("webmail_ok", UNSET)
        webmail_ok: TestResult | Unset
        if isinstance(_webmail_ok, Unset):
            webmail_ok = UNSET
        else:
            webmail_ok = TestResult.from_dict(_webmail_ok)

        _postfix = d.pop("postfix", UNSET)
        postfix: TestResult | Unset
        if isinstance(_postfix, Unset):
            postfix = UNSET
        else:
            postfix = TestResult.from_dict(_postfix)

        _ox = d.pop("ox", UNSET)
        ox: TestResult | Unset
        if isinstance(_ox, Unset):
            ox = UNSET
        else:
            ox = TestResult.from_dict(_ox)

        _cert = d.pop("cert", UNSET)
        cert: TestResult | Unset
        if isinstance(_cert, Unset):
            cert = UNSET
        else:
            cert = TestResult.from_dict(_cert)

        domain = cls(
            name=name,
            state=state,
            delivery=delivery,
            features=features,
            mx_name=mx_name,
            valid=valid,
            active=active,
            webmail=webmail,
            webmail_domain=webmail_domain,
            imap_domain=imap_domain,
            smtp_domain=smtp_domain,
            context_name=context_name,
            transport=transport,
            public_alias=public_alias,
            public_alias_rules=public_alias_rules,
            store_name=store_name,
            domain_exist=domain_exist,
            mx=mx,
            cname_imap=cname_imap,
            cname_smtp=cname_smtp,
            cname_webmail=cname_webmail,
            spf=spf,
            dkim=dkim,
            webmail_ok=webmail_ok,
            postfix=postfix,
            ox=ox,
            cert=cert,
        )

        domain.additional_properties = d
        return domain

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
