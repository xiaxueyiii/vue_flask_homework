from datetime import datetime
from typing import Any, Optional, Tuple

from sqlalchemy import and_

from db.models.falldown_device import FalldownDevice
from db import Session, engine

class FalldownDeviceService:
    WRITABLE_FIELDS = (
        "DeviceCode",
        "Status",
        "Model",
        "ContactPhones",
        "Phone",
        "Flag",
        "CreateBy",
        "UpdateBy",
        "Remark",
    )

    @staticmethod
    def _format_datetime(value: Any) -> Optional[str]:
        if value is None:
            return None
        if isinstance(value, datetime):
            return value.strftime("%Y-%m-%d %H:%M:%S")
        return str(value)

    @staticmethod
    def _to_dict(model: FalldownDevice) -> dict:
        return {
            "Id": int(model.Id) if model.Id is not None else None,
            "DeviceCode": model.DeviceCode,
            "Status": model.Status,
            "Model": model.Model,
            "ContactPhones": model.ContactPhones,
            "Phone": model.Phone,
            "Flag": model.Flag,
            "CreateBy": model.CreateBy,
            "CreateTime": FalldownDeviceService._format_datetime(model.CreateTime),
            "UpdateBy": model.UpdateBy,
            "UpdateTime": FalldownDeviceService._format_datetime(model.UpdateTime),
            "DeleteTime": FalldownDeviceService._format_datetime(model.DeleteTime),
            "Remark": model.Remark,
        }

    @staticmethod
    def _apply_values(model: FalldownDevice, data: dict) -> None:
        for field in FalldownDeviceService.WRITABLE_FIELDS:
            if field in data:
                setattr(model, field, data.get(field))

    @staticmethod
    def list_falldown_device(
        filters: Optional[dict] = None,
        page_num: int = 1,
        page_size: int = 10
    ) -> Tuple[int, list[dict]]:
        with Session(engine) as session:
            base_query = session.query(FalldownDevice).filter(FalldownDevice.DeleteTime.is_(None))
            sql_filters = []
            
            if filters:
                device_code = filters.get("DeviceCode")
                if device_code:
                    sql_filters.append(FalldownDevice.DeviceCode.like(f"%{device_code}%"))

                model = filters.get("Model")
                if model:
                    sql_filters.append(FalldownDevice.Model.like(f"%{model}%"))

                status = filters.get("Status")
                if status:
                    sql_filters.append(FalldownDevice.Status == status)

            if sql_filters:
                base_query = base_query.filter(and_(*sql_filters))

            total = base_query.count()
            rows = (
                base_query.order_by(FalldownDevice.Id.desc())
                .offset((page_num - 1) * page_size)
                .limit(page_size)
                .all()
            )

            return total, [FalldownDeviceService._to_dict(row) for row in rows]

    @staticmethod
    def add(data: dict) -> Optional[dict]:
        """
        添加跌倒设备
        """
        with Session(engine) as session:
            try:
                model = FalldownDevice()
                FalldownDeviceService._apply_values(model, data)
                model.Id = None
                model.Status = model.Status or "0"
                model.CreateTime = datetime.now()
                model.DeleteTime = None
                session.add(model)
                session.flush()
                result = FalldownDeviceService._to_dict(model)
                session.commit()
                return result
            except Exception:
                session.rollback()
                raise



    @staticmethod
    def get_by_id(id: int) -> Optional[dict]:
        with Session(engine) as session:
            model = (
                session.query(FalldownDevice)
                .filter(FalldownDevice.Id == id, FalldownDevice.DeleteTime.is_(None))
                .first()
            )
            return FalldownDeviceService._to_dict(model) if model else None

    @staticmethod
    def get_all_falldown_device(filters: Optional[dict] = None) -> list[dict]:
        with Session(engine) as session:
            base_query = session.query(FalldownDevice).filter(FalldownDevice.DeleteTime.is_(None))
            sql_filters = []
            if filters:
                if filters.get("DeviceCode"):
                    sql_filters.append(FalldownDevice.DeviceCode.like(f"%{filters['DeviceCode']}%"))
                if filters.get("Model"):
                    sql_filters.append(FalldownDevice.Model.like(f"%{filters['Model']}%"))
                if filters.get("Status"):
                    sql_filters.append(FalldownDevice.Status == filters["Status"])
            if sql_filters:
                base_query = base_query.filter(and_(*sql_filters))
            rows = base_query.order_by(FalldownDevice.Id.desc()).all()
            return [FalldownDeviceService._to_dict(row) for row in rows]

    @staticmethod
    def update(data: dict) -> Optional[dict]:
        device_id = data.get("Id")
        if not device_id:
            return None

        with Session(engine) as session:
            try:
                model = (
                    session.query(FalldownDevice)
                    .filter(FalldownDevice.Id == int(device_id), FalldownDevice.DeleteTime.is_(None))
                    .first()
                )
                if not model:
                    return None

                FalldownDeviceService._apply_values(model, data)
                model.UpdateTime = datetime.now()
                session.flush()
                result = FalldownDeviceService._to_dict(model)
                session.commit()
                return result
            except Exception:
                session.rollback()
                raise


    @staticmethod
    def delete(Id: int) -> bool:
        with Session(engine) as session:
            try:
                model = (
                    session.query(FalldownDevice)
                    .filter(FalldownDevice.Id == int(Id), FalldownDevice.DeleteTime.is_(None))
                    .first()
                )
                if not model:
                    return False
                model.DeleteTime = datetime.now()
                model.Flag = "2"
                session.commit()
                return True
            except Exception:
                session.rollback()
                raise
