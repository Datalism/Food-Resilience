from __future__ import annotations

from pathlib import Path
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models, schemas
from .adapters.dfc import need_to_dfc_like, offer_to_dfc_like
from .adapters.epcis import decision_to_epcis_like
from .db import Base, engine, get_db
from .services.decisions import commit_decision, get_mode
from .services.matching import propose_match

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Food Resilience Node",
    version="0.1.0",
    description=(
        "Research reference implementation for federated food-system coordination. "
        "Algorithms propose; identified people and organisations decide."
    ),
)

STATIC_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health(db: Session = Depends(get_db)):
    return {"status": "ok", "version": "0.1.0", "policy_mode": get_mode(db)}


@app.post("/organisations")
def create_organisation(payload: schemas.OrganisationCreate, db: Session = Depends(get_db)):
    obj = models.Organisation(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj


@app.get("/organisations")
def list_organisations(db: Session = Depends(get_db)):
    return db.scalars(select(models.Organisation)).all()


@app.post("/locations")
def create_location(payload: schemas.LocationCreate, db: Session = Depends(get_db)):
    obj = models.Location(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj


@app.get("/locations")
def list_locations(db: Session = Depends(get_db)):
    return db.scalars(select(models.Location)).all()


@app.post("/products")
def create_product(payload: schemas.ProductCreate, db: Session = Depends(get_db)):
    obj = models.Product(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj


@app.get("/products")
def list_products(db: Session = Depends(get_db)):
    return db.scalars(select(models.Product)).all()


@app.post("/offers")
def create_offer(payload: schemas.OfferCreate, db: Session = Depends(get_db)):
    obj = models.Offer(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "status": obj.status}


@app.get("/offers")
def list_offers(db: Session = Depends(get_db)):
    rows = db.scalars(select(models.Offer)).all()
    return [{
        "id": r.id, "organisation": r.organisation.name, "product": r.product.name,
        "quantity": r.quantity, "unit": r.unit, "price": r.unit_price,
        "region": r.location.region, "status": r.status
    } for r in rows]


@app.post("/needs")
def create_need(payload: schemas.NeedCreate, db: Session = Depends(get_db)):
    obj = models.Need(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "status": obj.status}


@app.get("/needs")
def list_needs(db: Session = Depends(get_db)):
    rows = db.scalars(select(models.Need)).all()
    return [{
        "id": r.id, "organisation": r.organisation.name, "product": r.product.name,
        "quantity": r.quantity, "unit": r.unit, "region": r.location.region,
        "priority": r.priority, "status": r.status
    } for r in rows]


@app.post("/capacities")
def create_capacity(payload: schemas.CapacityCreate, db: Session = Depends(get_db)):
    obj = models.Capacity(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "status": obj.status}


@app.get("/capacities")
def list_capacities(db: Session = Depends(get_db)):
    rows = db.scalars(select(models.Capacity)).all()
    return [{"id": r.id, "organisation": r.organisation.name, "kind": r.kind, "quantity": r.quantity,
             "unit": r.unit, "region": r.location.region, "status": r.status} for r in rows]


@app.post("/disruptions")
def create_disruption(payload: schemas.DisruptionCreate, db: Session = Depends(get_db)):
    obj = models.Disruption(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "active": obj.active}


@app.get("/disruptions")
def list_disruptions(db: Session = Depends(get_db)):
    return db.scalars(select(models.Disruption).where(models.Disruption.active.is_(True))).all()


@app.post("/matches/propose")
def match(payload: schemas.MatchRequest, db: Session = Depends(get_db)):
    need = db.get(models.Need, payload.need_id)
    if not need:
        raise HTTPException(404, "Need not found")
    if need.status != "open":
        raise HTTPException(409, f"Need is {need.status}")
    proposal = propose_match(db, need, payload.policy_mode)
    return {
        "proposal_id": proposal.id,
        "decision_status": proposal.status,
        "decision_boundary": "No allocation has occurred. An authorised human must accept or reject this proposal.",
        "total_quantity": proposal.total_quantity,
        "score": proposal.score,
        "reasoning": proposal.reasoning,
        "items": [
            {
                "offer_id": i.offer_id,
                "supplier": i.offer.organisation.name,
                "quantity": i.quantity,
                "distance_km": i.distance_km,
                "unit_price": i.unit_price,
            }
            for i in proposal.items
        ],
    }


@app.post("/decisions/commit")
def decide(payload: schemas.DecisionCommit, db: Session = Depends(get_db)):
    try:
        record = commit_decision(db, payload)
    except LookupError as e:
        raise HTTPException(404, str(e))
    except PermissionError as e:
        raise HTTPException(403, str(e))
    except ValueError as e:
        raise HTTPException(409, str(e))
    return {
        "decision_id": record.id,
        "action": record.action,
        "actor_id": record.actor_id,
        "actor_role": record.actor_role,
        "policy_mode": record.policy_mode,
        "created_at": record.created_at,
        "audit_rule": "Decision records are append-only in the reference design.",
    }


@app.get("/decisions")
def decisions(db: Session = Depends(get_db)):
    rows = db.scalars(select(models.DecisionRecord).order_by(models.DecisionRecord.created_at.desc())).all()
    return rows


@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    offers = db.scalars(select(models.Offer)).all()
    needs = db.scalars(select(models.Need)).all()
    disruptions = db.scalars(select(models.Disruption).where(models.Disruption.active.is_(True))).all()
    return {
        "policy_mode": get_mode(db),
        "open_offers": sum(1 for x in offers if x.status == "open"),
        "open_offer_quantity": sum(x.quantity for x in offers if x.status == "open"),
        "open_needs": sum(1 for x in needs if x.status == "open"),
        "open_need_quantity": sum(x.quantity for x in needs if x.status == "open"),
        "active_disruptions": len(disruptions),
        "decision_principle": "Algorithms recommend; authorised actors decide and remain accountable.",
    }


@app.get("/federation/export")
def federation_export(db: Session = Depends(get_db)):
    offers = db.scalars(select(models.Offer).where(models.Offer.visibility.in_(["network", "public"]))).all()
    needs = db.scalars(select(models.Need).where(models.Need.status == "open")).all()
    return {
        "node": "food-resilience-node-v0.1",
        "semantic_profile": "DFC-inspired illustrative export; validate against DFC v2 before production",
        "offers": [offer_to_dfc_like(x) for x in offers],
        "needs": [need_to_dfc_like(x) for x in needs],
    }


@app.get("/traceability/decisions")
def traceability_decisions(db: Session = Depends(get_db)):
    decisions = db.scalars(select(models.DecisionRecord)).all()
    return {
        "type": "EPCISDocument",
        "schemaVersion": "2.0",
        "conformance": "illustrative-only",
        "epcisBody": {"eventList": [decision_to_epcis_like(x) for x in decisions]},
    }
