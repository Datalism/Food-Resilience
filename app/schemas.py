from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field


class OrganisationCreate(BaseModel):
    name: str
    org_type: Literal["producer", "hub", "processor", "warehouse", "logistics", "municipality", "hospital", "other"]
    region: str


class LocationCreate(BaseModel):
    organisation_id: str
    name: str
    region: str
    latitude: float
    longitude: float


class ProductCreate(BaseModel):
    code: str
    name: str
    category: str
    default_unit: str = "kg"


class OfferCreate(BaseModel):
    organisation_id: str
    location_id: str
    product_id: str
    quantity: float = Field(gt=0)
    unit: str = "kg"
    unit_price: float | None = Field(default=None, ge=0)
    available_from: datetime
    available_to: datetime
    visibility: Literal["private", "trusted", "network", "public"] = "network"


class NeedCreate(BaseModel):
    organisation_id: str
    location_id: str
    product_id: str
    quantity: float = Field(gt=0)
    unit: str = "kg"
    max_unit_price: float | None = Field(default=None, ge=0)
    required_from: datetime
    required_to: datetime
    max_distance_km: float | None = Field(default=None, gt=0)
    priority: int = Field(default=0, ge=0, le=100)


class CapacityCreate(BaseModel):
    organisation_id: str
    location_id: str
    kind: Literal["storage", "cold_storage", "milling", "processing", "transport"]
    quantity: float = Field(gt=0)
    unit: str
    available_from: datetime
    available_to: datetime


class DisruptionCreate(BaseModel):
    kind: Literal["drought", "heat", "wildfire", "fertilizer", "energy", "logistics", "warehouse", "transport", "other"]
    region: str
    severity: int = Field(ge=1, le=5)
    product_id: str | None = None
    notes: str = ""


class MatchRequest(BaseModel):
    need_id: str
    policy_mode: Literal["normal", "heightened", "emergency"] = "normal"


class DecisionCommit(BaseModel):
    action: Literal["accept_match", "reject_match", "set_mode"]
    object_id: str
    actor_id: str
    actor_role: Literal[
        "producer",
        "buyer",
        "hub_operator",
        "logistics_operator",
        "regional_coordinator",
        "emergency_authority",
        "system_administrator",
    ]
    organisation_id: str | None = None
    rationale: str = Field(min_length=3)
    legal_basis: str | None = None
    requested_mode: Literal["normal", "heightened", "emergency"] | None = None
