from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Any, Optional, Tuple

from sqlalchemy import and_

from db import Session, engine
from db.models.sys_project_info import ProjectInfo


class ProjectInfoService:
    FIELD_MAP = {
        "id": "Id",
        "prjName": "PrjName",
        "prjCode": "PrjCode",
        "prjType": "PrjType",
        "prjStatus": "PrjStatus",
        "prjDesc": "PrjDesc",
        "startDate": "StartDate",
        "endDate": "EndDate",
        "manager": "Manager",
        "money": "Money",
        "remark": "Remark",
        "createBy": "CreateBy",
        "updateBy": "UpdateBy",
    }

    @staticmethod
    def _format_date(value: Any) -> Optional[str]:
        if value is None:
            return None
        if isinstance(value, datetime):
            return value.strftime("%Y-%m-%d")
        if isinstance(value, date):
            return value.strftime("%Y-%m-%d")
        return str(value)[:10]

    @staticmethod
    def _format_datetime(value: Any) -> Optional[str]:
        if value is None:
            return None
        if isinstance(value, datetime):
            return value.strftime("%Y-%m-%d %H:%M:%S")
        return str(value)

    @staticmethod
    def _parse_date(value: Any) -> Optional[datetime]:
        if value is None or value == "":
            return None
        if isinstance(value, datetime):
            return value
        if isinstance(value, date):
            return datetime.combine(value, datetime.min.time())

        text = str(value).strip()
        for fmt in ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S", "%Y/%m/%d"):
            try:
                return datetime.strptime(text[:19], fmt)
            except ValueError:
                continue
        return None

    @staticmethod
    def _parse_decimal(value: Any) -> Optional[Decimal]:
        if value is None or value == "":
            return None
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError):
            return None

    @staticmethod
    def _get_value(data: dict, camel_key: str) -> Any:
        db_key = ProjectInfoService.FIELD_MAP[camel_key]
        return data[camel_key] if camel_key in data else data.get(db_key)

    @staticmethod
    def _to_dict(model: ProjectInfo) -> dict:
        money = model.Money
        return {
            "id": int(model.Id) if model.Id is not None else None,
            "prjName": model.PrjName,
            "prjCode": model.PrjCode,
            "prjType": int(model.PrjType) if model.PrjType is not None else None,
            "prjStatus": model.PrjStatus,
            "prjDesc": model.PrjDesc,
            "startDate": ProjectInfoService._format_date(model.StartDate),
            "endDate": ProjectInfoService._format_date(model.EndDate),
            "manager": model.Manager,
            "money": float(money) if money is not None else None,
            "remark": model.Remark,
            "createBy": model.CreateBy,
            "updateBy": model.UpdateBy,
            "createTime": ProjectInfoService._format_datetime(model.CreateTime),
            "updateTime": ProjectInfoService._format_datetime(model.UpdateTime),
            "deleteTime": ProjectInfoService._format_datetime(model.DeleteTime),
        }

    @staticmethod
    def _apply_values(model: ProjectInfo, data: dict) -> None:
        for camel_key, db_key in ProjectInfoService.FIELD_MAP.items():
            if camel_key == "id":
                continue
            if camel_key not in data and db_key not in data:
                continue

            value = ProjectInfoService._get_value(data, camel_key)
            if camel_key in ("startDate", "endDate"):
                value = ProjectInfoService._parse_date(value)
            elif camel_key == "money":
                value = ProjectInfoService._parse_decimal(value)

            setattr(model, db_key, value)

    @staticmethod
    def list_project_info(
        filters: Optional[dict] = None,
        page_num: int = 1,
        page_size: int = 10,
    ) -> Tuple[int, list[dict]]:
        with Session(engine) as session:
            base_query = session.query(ProjectInfo).filter(ProjectInfo.DeleteTime.is_(None))
            sql_filters = []

            if filters:
                filter_columns = {
                    "prjName": ProjectInfo.PrjName,
                    "prjCode": ProjectInfo.PrjCode,
                    "manager": ProjectInfo.Manager,
                    "prjStatus": ProjectInfo.PrjStatus,
                }
                for key, column in filter_columns.items():
                    value = filters.get(key)
                    if value is None or str(value).strip() == "":
                        continue
                    text = str(value).strip()
                    if key == "prjStatus":
                        sql_filters.append(column == text)
                    else:
                        sql_filters.append(column.like(f"%{text}%"))

            if sql_filters:
                base_query = base_query.filter(and_(*sql_filters))

            total = base_query.count()
            rows = (
                base_query.order_by(ProjectInfo.Id.desc())
                .offset((page_num - 1) * page_size)
                .limit(page_size)
                .all()
            )
            return total, [ProjectInfoService._to_dict(row) for row in rows]

    @staticmethod
    def get_by_id(project_id: int) -> Optional[dict]:
        with Session(engine) as session:
            model = (
                session.query(ProjectInfo)
                .filter(ProjectInfo.Id == project_id, ProjectInfo.DeleteTime.is_(None))
                .first()
            )
            return ProjectInfoService._to_dict(model) if model else None

    @staticmethod
    def add(data: dict) -> Optional[dict]:
        with Session(engine) as session:
            try:
                model = ProjectInfo()
                ProjectInfoService._apply_values(model, data)
                model.Id = None
                model.CreateTime = datetime.now()
                model.DeleteTime = None
                session.add(model)
                session.flush()
                result = ProjectInfoService._to_dict(model)
                session.commit()
                return result
            except Exception:
                session.rollback()
                raise

    @staticmethod
    def update(data: dict) -> Optional[dict]:
        project_id = data.get("id") or data.get("Id")
        if not project_id:
            return None

        with Session(engine) as session:
            try:
                model = (
                    session.query(ProjectInfo)
                    .filter(ProjectInfo.Id == int(project_id), ProjectInfo.DeleteTime.is_(None))
                    .first()
                )
                if not model:
                    return None

                ProjectInfoService._apply_values(model, data)
                model.UpdateTime = datetime.now()
                session.flush()
                result = ProjectInfoService._to_dict(model)
                session.commit()
                return result
            except Exception:
                session.rollback()
                raise

    @staticmethod
    def delete(project_id: int) -> bool:
        with Session(engine) as session:
            try:
                model = (
                    session.query(ProjectInfo)
                    .filter(ProjectInfo.Id == int(project_id), ProjectInfo.DeleteTime.is_(None))
                    .first()
                )
                if not model:
                    return False
                model.DeleteTime = datetime.now()
                session.commit()
                return True
            except Exception:
                session.rollback()
                raise
