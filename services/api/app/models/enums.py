from enum import StrEnum


class Role(StrEnum):
    PSP_DRIVER = "psp_driver"
    PSP_DISPATCHER = "psp_dispatcher"
    PSP_ADMIN = "psp_admin"
    OVERSIGHT_VIEWER = "oversight_viewer"
    OVERSIGHT_ANALYST = "oversight_analyst"
    LAWMA_ADMIN = "lawma_admin"


class RouteSessionStatus(StrEnum):
    PLANNED = "planned"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class CollectionEventType(StrEnum):
    BIN_PICKUP = "bin_pickup"
    BULK_COLLECTION = "bulk_collection"
    TRANSFER = "transfer"


class MissedPickupReason(StrEnum):
    ACCESS_BLOCKED = "access_blocked"
    CONTAINER_MISSING = "container_missing"
    WRONG_SCHEDULE = "wrong_schedule"
    OTHER = "other"


class ComplianceSeverity(StrEnum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"
