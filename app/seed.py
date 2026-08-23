from datetime import datetime, timedelta, timezone
from sqlalchemy import select

from .db import Base, SessionLocal, engine
from .models import Capacity, Disruption, Location, Need, Offer, Organisation, Product, SystemState

Base.metadata.create_all(engine)
now = datetime.now(timezone.utc)

def main():
    db = SessionLocal()
    try:
        if db.scalar(select(Organisation.id).limit(1)):
            print("Database already contains data; seed skipped.")
            return
        orgs = [
            Organisation(name="Sörmland Farm Cooperative", org_type="producer", region="Södermanland"),
            Organisation(name="Östergötland Growers", org_type="producer", region="Östergötland"),
            Organisation(name="Västmanland Farm Group", org_type="producer", region="Västmanland"),
            Organisation(name="Mälardalen Food Hub", org_type="hub", region="Stockholm"),
            Organisation(name="Stockholm Municipal Kitchens", org_type="municipality", region="Stockholm"),
            Organisation(name="Regional Hospital", org_type="hospital", region="Stockholm"),
            Organisation(name="Nordic Cold Store", org_type="warehouse", region="Stockholm"),
            Organisation(name="Lake Freight Cooperative", org_type="logistics", region="Stockholm"),
        ]
        db.add_all(orgs); db.flush()
        coords={
            "Sörmland Farm Cooperative":(59.03,16.59),"Östergötland Growers":(58.41,15.62),
            "Västmanland Farm Group":(59.61,16.55),"Mälardalen Food Hub":(59.33,18.02),
            "Stockholm Municipal Kitchens":(59.33,18.07),"Regional Hospital":(59.35,18.03),
            "Nordic Cold Store":(59.29,17.98),"Lake Freight Cooperative":(59.31,18.01)}
        locs={}
        for o in orgs:
            lat,lon=coords[o.name]
            loc=Location(organisation_id=o.id,name=o.name+" site",region=o.region,latitude=lat,longitude=lon)
            db.add(loc); db.flush(); locs[o.name]=loc
        potatoes=Product(code="POTATO-SE",name="Potatoes",category="vegetable",default_unit="tonne")
        wheat=Product(code="WHEAT-SE",name="Milling wheat",category="cereal",default_unit="tonne")
        db.add_all([potatoes,wheat]); db.flush()
        for name,qty,price in [("Sörmland Farm Cooperative",8,4.2),("Östergötland Growers",11,4.0),("Västmanland Farm Group",7,4.4)]:
            o=next(x for x in orgs if x.name==name)
            db.add(Offer(organisation_id=o.id,location_id=locs[name].id,product_id=potatoes.id,quantity=qty,unit="tonne",unit_price=price,available_from=now,available_to=now+timedelta(days=45),visibility="network"))
        buyer=next(x for x in orgs if x.name=="Stockholm Municipal Kitchens")
        hosp=next(x for x in orgs if x.name=="Regional Hospital")
        db.add(Need(organisation_id=buyer.id,location_id=locs[buyer.name].id,product_id=potatoes.id,quantity=20,unit="tonne",max_unit_price=5.0,required_from=now,required_to=now+timedelta(days=30),max_distance_km=300,priority=30))
        db.add(Need(organisation_id=hosp.id,location_id=locs[hosp.name].id,product_id=potatoes.id,quantity=5,unit="tonne",max_unit_price=5.5,required_from=now,required_to=now+timedelta(days=30),max_distance_km=300,priority=70))
        store=next(x for x in orgs if x.name=="Nordic Cold Store")
        db.add(Capacity(organisation_id=store.id,location_id=locs[store.name].id,kind="cold_storage",quantity=40,unit="pallet",available_from=now,available_to=now+timedelta(days=60)))
        haulier=next(x for x in orgs if x.name=="Lake Freight Cooperative")
        db.add(Capacity(organisation_id=haulier.id,location_id=locs[haulier.name].id,kind="transport",quantity=18,unit="pallet",available_from=now,available_to=now+timedelta(days=60)))
        db.add(SystemState(key="policy_mode",value="normal"))
        db.commit()
        print("Synthetic Swedish demo data loaded.")
    finally:
        db.close()

if __name__ == "__main__":
    main()
