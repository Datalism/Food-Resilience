from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .db import Base


def uid() -> str:
    return str(uuid.uuid4())


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


class Organisation(Base):
    __tablename__ = "organisations"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    name: Mapped[str] = mapped_column(String, unique=True)
    org_type: Mapped[str] = mapped_column(String)
    region: Mapped[str] = mapped_column(String)


class Location(Base):
    __tablename__ = "locations"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    organisation_id: Mapped[str] = mapped_column(ForeignKey("organisations.id"))
    name: Mapped[str] = mapped_column(String)
    region: Mapped[str] = mapped_column(String)
    latitude: Mapped[float] = mapped_column(Float)
    longitude: Mapped[float] = mapped_column(Float)
    organisation: Mapped[Organisation] = relationship()


class Product(Base):
    __tablename__ = "products"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    code: Mapped[str] = mapped_column(String, unique=True)
    name: Mapped[str] = mapped_column(String)
    category: Mapped[str] = mapped_column(String)
    default_unit: Mapped[str] = mapped_column(String, default="kg")


class Offer(Base):
    __tablename__ = "offers"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    organisation_id: Mapped[str] = mapped_column(ForeignKey("organisations.id"))
    location_id: Mapped[str] = mapped_column(ForeignKey("locations.id"))
    product_id: Mapped[str] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[float] = mapped_column(Float)
    unit: Mapped[str] = mapped_column(String, default="kg")
    unit_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    available_from: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    available_to: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    visibility: Mapped[str] = mapped_column(String, default="network")
    status: Mapped[str] = mapped_column(String, default="open")
    product: Mapped[Product] = relationship()
    location: Mapped[Location] = relationship()
    organisation: Mapped[Organisation] = relationship()


class Need(Base):
    __tablename__ = "needs"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    organisation_id: Mapped[str] = mapped_column(ForeignKey("organisations.id"))
    location_id: Mapped[str] = mapped_column(ForeignKey("locations.id"))
    product_id: Mapped[str] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[float] = mapped_column(Float)
    unit: Mapped[str] = mapped_column(String, default="kg")
    max_unit_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    required_from: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    required_to: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    max_distance_km: Mapped[float | None] = mapped_column(Float, nullable=True)
    priority: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[str] = mapped_column(String, default="open")
    product: Mapped[Product] = relationship()
    location: Mapped[Location] = relationship()
    organisation: Mapped[Organisation] = relationship()


class Capacity(Base):
    __tablename__ = "capacities"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    organisation_id: Mapped[str] = mapped_column(ForeignKey("organisations.id"))
    location_id: Mapped[str] = mapped_column(ForeignKey("locations.id"))
    kind: Mapped[str] = mapped_column(String)  # storage, cold_storage, milling, transport
    quantity: Mapped[float] = mapped_column(Float)
    unit: Mapped[str] = mapped_column(String)
    available_from: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    available_to: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    status: Mapped[str] = mapped_column(String, default="available")
    organisation: Mapped[Organisation] = relationship()
    location: Mapped[Location] = relationship()


class Disruption(Base):
    __tablename__ = "disruptions"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    kind: Mapped[str] = mapped_column(String)
    region: Mapped[str] = mapped_column(String)
    severity: Mapped[int] = mapped_column(Integer)  # 1-5
    product_id: Mapped[str | None] = mapped_column(ForeignKey("products.id"), nullable=True)
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    ends_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    notes: Mapped[str] = mapped_column(Text, default="")
    active: Mapped[bool] = mapped_column(Boolean, default=True)


class MatchProposal(Base):
    __tablename__ = "match_proposals"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    need_id: Mapped[str] = mapped_column(ForeignKey("needs.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    policy_mode: Mapped[str] = mapped_column(String, default="normal")
    status: Mapped[str] = mapped_column(String, default="proposed")
    total_quantity: Mapped[float] = mapped_column(Float, default=0)
    score: Mapped[float] = mapped_column(Float, default=0)
    reasoning_json: Mapped[str] = mapped_column(Text, default="{}")
    need: Mapped[Need] = relationship()
    items: Mapped[list[MatchProposalItem]] = relationship(cascade="all, delete-orphan")

    @property
    def reasoning(self):
        return json.loads(self.reasoning_json or "{}")


class MatchProposalItem(Base):
    __tablename__ = "match_proposal_items"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    proposal_id: Mapped[str] = mapped_column(ForeignKey("match_proposals.id"))
    offer_id: Mapped[str] = mapped_column(ForeignKey("offers.id"))
    quantity: Mapped[float] = mapped_column(Float)
    distance_km: Mapped[float] = mapped_column(Float)
    unit_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    offer: Mapped[Offer] = relationship()


class Allocation(Base):
    __tablename__ = "allocations"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    proposal_id: Mapped[str] = mapped_column(ForeignKey("match_proposals.id"), unique=True)
    need_id: Mapped[str] = mapped_column(ForeignKey("needs.id"))
    committed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    committed_by_decision_id: Mapped[str | None] = mapped_column(String, nullable=True)
    status: Mapped[str] = mapped_column(String, default="committed")


class DecisionRecord(Base):
    __tablename__ = "decision_records"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    action: Mapped[str] = mapped_column(String)
    object_type: Mapped[str] = mapped_column(String)
    object_id: Mapped[str] = mapped_column(String)
    actor_id: Mapped[str] = mapped_column(String)
    actor_role: Mapped[str] = mapped_column(String)
    organisation_id: Mapped[str | None] = mapped_column(String, nullable=True)
    policy_mode: Mapped[str] = mapped_column(String, default="normal")
    rationale: Mapped[str] = mapped_column(Text)
    legal_basis: Mapped[str | None] = mapped_column(Text, nullable=True)
    previous_state: Mapped[str | None] = mapped_column(Text, nullable=True)
    new_state: Mapped[str | None] = mapped_column(Text, nullable=True)


class SystemState(Base):
    __tablename__ = "system_state"
    key: Mapped[str] = mapped_column(String, primary_key=True)
    value: Mapped[str] = mapped_column(String)
