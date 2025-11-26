
from typing import Union, List

from fastapi import FastAPI

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from create_sql import Measurement, Base, Calibration, PumpSpeed
from pydantic import BaseModel
from datetime import datetime as dt
import pandas as pd
import numpy as np

app = FastAPI()

# Database setup
DATABASE_URL = "sqlite:///groningen_measurements2.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Pydantic model for Measurement
from datetime import datetime

class MeasurementOut(BaseModel):
    id: int
    c415: float | None = None
    c445: float | None = None
    c480: float | None = None
    c515: float | None = None
    c555: float | None = None
    c590: float | None = None
    c630: float | None = None
    c680: float | None = None
    datetime: datetime
    reactor: str
    scatter: bool | None = None
    experiment_id: int

    class Config:
        orm_mode = True


@app.get("/")
async def read_root():
    return {"Hello": "World"}



# Endpoint to get all measurements
@app.get("/measurements", response_model=List[MeasurementOut])
async def get_measurements():
    session = SessionLocal()
    try:
        measurements = session.query(Measurement).all()
        return measurements
    finally:
        session.close()

# Endpoint to get measurements for a specific experiment
from fastapi.responses import JSONResponse

@app.get("/experiments/{experiment_id}/measurements")
async def get_measurements_for_experiment(experiment_id: int):
    session = SessionLocal()
    try:
        measurements = (
            session.query(Measurement)
            .filter(Measurement.experiment_id == experiment_id)
            .order_by(Measurement.datetime.desc())
            .limit(100)
            .all()
        )
        # Reverse to chronological order (oldest to newest)
        measurements = list(reversed(measurements))
        # Group by reactor and scatter
        reactors = {}
        for m in measurements:
            r = m.reactor
            s = str(m.scatter)  # Use string keys for JSON compatibility ("True"/"False")
            if r not in reactors:
                reactors[r] = {}
            if s not in reactors[r]:
                reactors[r][s] = {
                    "dates": [],
                    "c415": [],
                    "c445": [],
                    "c480": [],
                    "c515": [],
                    "c555": [],
                    "c590": [],
                    "c630": [],
                    "c680": []
                }
            reactors[r][s]["dates"].append(m.datetime.isoformat() if m.datetime else None)
            reactors[r][s]["c415"].append(m.c415)
            reactors[r][s]["c445"].append(m.c445)
            reactors[r][s]["c480"].append(m.c480)
            reactors[r][s]["c515"].append(m.c515)
            reactors[r][s]["c555"].append(m.c555)
            reactors[r][s]["c590"].append(m.c590)
            reactors[r][s]["c630"].append(m.c630)
            reactors[r][s]["c680"].append(m.c680)
        return JSONResponse(content=reactors)
    finally:
        session.close()

@app.get("/experiments/{experiment_id}/measurements_test")
async def get_measurements_for_experiment(experiment_id: int):
    session = SessionLocal()
    try:
        measurements = (
            session.query(Measurement)
            .filter(Measurement.experiment_id == experiment_id)
            .filter(Measurement.scatter==0)
            .order_by(Measurement.datetime.desc())
            .limit(4000)
            .all()
        )
        by_reactor = {}
        for m in measurements:
            reactor = m.reactor
            if reactor not in by_reactor:
                by_reactor[reactor] = []
            by_reactor[reactor].append(m)
        return by_reactor
    finally:
        session.close()

@app.get("/experiments/{experiment_id}/od")
async def get_measurements_for_experiment(experiment_id: int):
    session = SessionLocal()
    try:
        calibrations =  (session.query(Calibration)
            .filter(Calibration.experiment_id == experiment_id)
            .order_by(Calibration.datetime.desc())
            .group_by(Calibration.reactor).all()
        )
        ## only get measurements for reactors with calibrations
        by_reactor = {}
        for c in calibrations:
            print(c.reactor, c.datetime)
            df = pd.read_sql(session.query(Measurement)
                .filter(Measurement.experiment_id == experiment_id)
                .filter(Measurement.reactor==c.reactor)
                .filter(Measurement.scatter==0)
                .order_by(Measurement.datetime.desc())
                .limit(4000).statement, engine)
            
            target = dt.fromisoformat('2025-11-21T20:00:00')
            delta = pd.Timedelta(minutes=10)
            mask = (df["datetime"] >= target - delta) & (df["datetime"] <= target + delta)
            startvalue = df.loc[mask, "680nm"].median()
            OD0 = 10 ** c.OD * startvalue
            print("OD0", OD0)
            df["OD"] = np.log10(OD0 / df["680nm"])
            df["datetime"] = df["datetime"].astype(str)
            by_reactor[str(c.reactor)] = df[["datetime", "OD"]].to_dict(orient="records")
        return JSONResponse(content=by_reactor)
    finally:
        session.close()

@app.get("/experiments/{experiment_id}/data")
async def get_measurements_for_experiment(experiment_id: int):
    session = SessionLocal()
    try:
        calibrations =  (session.query(Calibration)
            .filter(Calibration.experiment_id == experiment_id)
            .order_by(Calibration.datetime.desc())
            .group_by(Calibration.reactor).all()
        )
        # ## only get measurements for reactors with calibrations
        by_reactor = {}
        for c in calibrations:
            by_reactor[str(c.reactor)] = {}

            df = pd.read_sql(session.query(Measurement)
                .filter(Measurement.experiment_id == experiment_id)
                .filter(Measurement.reactor==c.reactor)
                .filter(Measurement.scatter==0)
                .order_by(Measurement.datetime.desc())
                .limit(4000).statement, engine)
            
            target = dt.fromisoformat('2025-11-21T20:00:00')
            delta = pd.Timedelta(minutes=10)
            mask = (df["datetime"] >= target - delta) & (df["datetime"] <= target + delta)
            startvalue = df.loc[mask, "680nm"].median()
            OD0 = 10 ** c.OD * startvalue
            
            df["OD"] = np.log10(OD0 / df["680nm"])
            df["datetime"] = df["datetime"].astype(str)
            by_reactor[str(c.reactor)]["OD"] = df[["datetime", "OD"]].to_dict(orient="records")

            print(c.reactor, c.datetime)
            pump_speed_df = pd.read_sql(session.query(PumpSpeed)
                .filter(PumpSpeed.experiment_id == experiment_id)
                .order_by(PumpSpeed.datetime.desc()).statement, engine)
            pump_speed_df["datetime"] = pump_speed_df["datetime"].astype(str)
            repeat_pump_speed_df = pd.DataFrame(np.repeat(pump_speed_df.values, 2, axis=0), columns=pump_speed_df.columns).sort_values("datetime").reset_index(drop=True)
            first_od_dt = df["datetime"].min()
            print("FIRST", first_od_dt)
            last_od_dt = df["datetime"].max()
            print("LAST", last_od_dt)
            repeat_pump_speed_df.loc[0, "datetime"] = first_od_dt
            repeat_pump_speed_df.loc[len(repeat_pump_speed_df)-1, "datetime"] = last_od_dt
            for i in range(2, len(repeat_pump_speed_df)-1,2):
                prev_dt = repeat_pump_speed_df.loc[i-1, "datetime"]
                repeat_pump_speed_df.loc[i, "datetime"] = prev_dt
            print("REAPEAT", repeat_pump_speed_df)
            by_reactor[str(c.reactor)]["pump_speed"] = repeat_pump_speed_df.to_dict(orient="records")

        return JSONResponse(content=by_reactor)
    finally:
        session.close()
class CalibrationIn(BaseModel):
    datetime: datetime
    reactor: str
    OD: float
    experiment_id: int


@app.post("/calibrations/add")
async def create_calibrations(calibration: CalibrationIn):
    print("Received calibration:", calibration)
    session = SessionLocal()
    try:
        db_calibration = Calibration(
            datetime=calibration.datetime,
            reactor=calibration.reactor,
            OD=calibration.OD,
            experiment_id=calibration.experiment_id
        )
        session.add(db_calibration)
        session.commit()
        session.refresh(db_calibration)
        return {"status": "success", "id": db_calibration.id}
    except Exception as e:
        session.rollback()
        return {"status": "error", "message": str(e)}
    finally:
        session.close()
