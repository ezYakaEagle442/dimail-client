from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.module_status import ModuleStatus


T = TypeVar("T", bound="ServerStatus")


@_attrs_define
class ServerStatus:
    """
    Attributes:
        remote_module (ModuleStatus):
        certbot_module (ModuleStatus):
        opendkim_module (ModuleStatus):
        openxchange_module (ModuleStatus):
        sql_api_module (ModuleStatus):
        sql_dkim_module (ModuleStatus):
        sql_imap_module (ModuleStatus):
        sql_postfix_module (ModuleStatus):
        business_module (ModuleStatus):
        status (bool):
    """

    remote_module: ModuleStatus
    certbot_module: ModuleStatus
    opendkim_module: ModuleStatus
    openxchange_module: ModuleStatus
    sql_api_module: ModuleStatus
    sql_dkim_module: ModuleStatus
    sql_imap_module: ModuleStatus
    sql_postfix_module: ModuleStatus
    business_module: ModuleStatus
    status: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        remote_module = self.remote_module.to_dict()

        certbot_module = self.certbot_module.to_dict()

        opendkim_module = self.opendkim_module.to_dict()

        openxchange_module = self.openxchange_module.to_dict()

        sql_api_module = self.sql_api_module.to_dict()

        sql_dkim_module = self.sql_dkim_module.to_dict()

        sql_imap_module = self.sql_imap_module.to_dict()

        sql_postfix_module = self.sql_postfix_module.to_dict()

        business_module = self.business_module.to_dict()

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "remote_module": remote_module,
                "certbot_module": certbot_module,
                "opendkim_module": opendkim_module,
                "openxchange_module": openxchange_module,
                "sql_api_module": sql_api_module,
                "sql_dkim_module": sql_dkim_module,
                "sql_imap_module": sql_imap_module,
                "sql_postfix_module": sql_postfix_module,
                "business_module": business_module,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.module_status import ModuleStatus

        d = dict(src_dict)
        remote_module = ModuleStatus.from_dict(d.pop("remote_module"))

        certbot_module = ModuleStatus.from_dict(d.pop("certbot_module"))

        opendkim_module = ModuleStatus.from_dict(d.pop("opendkim_module"))

        openxchange_module = ModuleStatus.from_dict(d.pop("openxchange_module"))

        sql_api_module = ModuleStatus.from_dict(d.pop("sql_api_module"))

        sql_dkim_module = ModuleStatus.from_dict(d.pop("sql_dkim_module"))

        sql_imap_module = ModuleStatus.from_dict(d.pop("sql_imap_module"))

        sql_postfix_module = ModuleStatus.from_dict(d.pop("sql_postfix_module"))

        business_module = ModuleStatus.from_dict(d.pop("business_module"))

        status = d.pop("status")

        server_status = cls(
            remote_module=remote_module,
            certbot_module=certbot_module,
            opendkim_module=opendkim_module,
            openxchange_module=openxchange_module,
            sql_api_module=sql_api_module,
            sql_dkim_module=sql_dkim_module,
            sql_imap_module=sql_imap_module,
            sql_postfix_module=sql_postfix_module,
            business_module=business_module,
            status=status,
        )

        server_status.additional_properties = d
        return server_status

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
