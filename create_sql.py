from sqlalchemy import (
    Column, Integer, String, Float, DateTime, Boolean,
    ForeignKey, create_engine
)
from sqlalchemy.types import TypeDecorator
import datetime
from sqlalchemy.orm import declarative_base, relationship


# Custom type for UNIX timestamp <-> datetime
class UnixTimestamp(TypeDecorator):
    impl = Integer

    def process_bind_param(self, value, dialect):
        if isinstance(value, datetime.datetime):
            return int(value.timestamp())
        return value

    def process_result_value(self, value, dialect):
        if value is not None:
            return datetime.datetime.fromtimestamp(value)
        return value

Base = declarative_base()

class Reactor(Base):
    __tablename__ = "reactor"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    experiments = relationship("Experiment", back_populates="reactor")


class Experiment(Base):
    __tablename__ = "experiment"

    id = Column(Integer, primary_key=True)
    experiment_name = Column(String, nullable=False)
    datetime = Column(DateTime, nullable=False)

    reactor_id = Column(Integer, ForeignKey("reactor.id"), nullable=True)
    reactor = relationship("Reactor", back_populates="experiments")

    measurements = relationship("Measurement", back_populates="experiment")



class Measurement(Base):
    __tablename__ = "measurement"

    id = Column(Integer, primary_key=True)

    c415 = Column("415nm", Float)
    c445 = Column("445nm", Float)
    c480 = Column("480nm", Float)
    c515 = Column("515nm", Float)
    c555 = Column("555nm", Float)
    c590 = Column("590nm", Float)
    c630 = Column("630nm", Float)
    c680 = Column("680nm", Float)

    datetime = Column(UnixTimestamp, nullable=False)
    reactor = Column(String, nullable=False)
    scatter = Column(Boolean, default=False)

    experiment_id = Column(Integer, ForeignKey("experiment.id"), nullable=False)
    experiment = relationship("Experiment", back_populates="measurements")


class Calibration(Base):
    __tablename__ = "calibration"

    id = Column(Integer, primary_key=True)
    datetime = Column(UnixTimestamp, nullable=False)
    reactor = Column(String, nullable=False)
    OD = Column(Float, nullable=False)
    experiment_id = Column(Integer, ForeignKey("experiment.id"), nullable=False)
    experiment = relationship("Experiment")


class PumpSpeed(Base):
    __tablename__ = "pump_speed"

    id = Column(Integer, primary_key=True)
    experiment_id = Column(Integer, ForeignKey("experiment.id"), nullable=False)
    reactor = Column(String, nullable=False)
    datetime = Column(UnixTimestamp, nullable=False)
    speed = Column(Integer, nullable=False)
    experiment = relationship("Experiment")


engine = create_engine("sqlite:///groningen_measurements2.db")
Base.metadata.create_all(engine)

