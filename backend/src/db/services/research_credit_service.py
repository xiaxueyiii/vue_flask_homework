from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Any, Optional, Tuple

from sqlalchemy import and_

from db import Session, engine
from db.models.research_credit import ResearchCredit


class ResearchCreditService:
    FIELD_MAP = {
        "id": "Id",
        "teacherName": "TeacherName",
        "creditType": "CreditType",
        "sourceTitle": "SourceTitle",
        "creditScore": "CreditScore",
        "creditDate": "CreditDate",
        "auditStatus": "AuditStatus",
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
        db_key = ResearchCreditService.FIELD_MAP[camel_key]
        return data[camel_key] if camel_key in data else data.get(db_key)

    @staticmethod
    def _to_dict(model: ResearchCredit) -> dict:
        credit_score = model.CreditScore
        return {
            "id": int(model.Id) if model.Id is not None else None,
            "teacherName": model.TeacherName,
            "creditType": model.CreditType,
            "sourceTitle": model.SourceTitle,
            "creditScore": float(credit_score) if credit_score is not None else None,
            "creditDate": ResearchCreditService._format_date(model.CreditDate),
            "auditStatus": model.AuditStatus,
            "remark": model.Remark,
            "createBy": model.CreateBy,
            "updateBy": model.UpdateBy,
            "createTime": ResearchCreditService._format_datetime(model.CreateTime),
            "updateTime": ResearchCreditService._format_datetime(model.UpdateTime),
            "deleteTime": ResearchCreditService._format_datetime(model.DeleteTime),
        }

    @staticmethod
    def _apply_values(model: ResearchCredit, data: dict) -> None:
        for camel_key, db_key in ResearchCreditService.FIELD_MAP.items():
            if camel_key == "id":
                continue
            if camel_key not in data and db_key not in data:
                continue

            value = ResearchCreditService._get_value(data, camel_key)
            if camel_key == "creditDate":
                value = ResearchCreditService._parse_date(value)
            elif camel_key == "creditScore":
                value = ResearchCreditService._parse_decimal(value)

            setattr(model, db_key, value)

    @staticmethod
    def list_research_credit(
        filters: Optional[dict] = None,
        page_num: int = 1,
        page_size: int = 10,
    ) -> Tuple[int, list[dict]]:
        page_num = max(int(page_num or 1), 1)
        page_size = max(min(int(page_size or 10), 100), 1)

        with Session(engine) as session:
            base_query = session.query(ResearchCredit).filter(ResearchCredit.DeleteTime.is_(None))
            sql_filters = []

            if filters:
                filter_columns = {
                    "teacherName": ResearchCredit.TeacherName,
                    "creditType": ResearchCredit.CreditType,
                    "sourceTitle": ResearchCredit.SourceTitle,
                    "auditStatus": ResearchCredit.AuditStatus,
                }
                exact_keys = {"creditType", "auditStatus"}
                for key, column in filter_columns.items():
                    value = filters.get(key)
                    if value is None or str(value).strip() == "":
                        continue
                    text = str(value).strip()
                    sql_filters.append(column == text if key in exact_keys else column.like(f"%{text}%"))

            if sql_filters:
                base_query = base_query.filter(and_(*sql_filters))

            total = base_query.count()
            rows = (
                base_query.order_by(ResearchCredit.Id.desc())
                .offset((page_num - 1) * page_size)
                .limit(page_size)
                .all()
            )
            return total, [ResearchCreditService._to_dict(row) for row in rows]

    @staticmethod
    def get_by_id(credit_id: int) -> Optional[dict]:
        with Session(engine) as session:
            model = (
                session.query(ResearchCredit)
                .filter(ResearchCredit.Id == int(credit_id), ResearchCredit.DeleteTime.is_(None))
                .first()
            )
            return ResearchCreditService._to_dict(model) if model else None

    @staticmethod
    def add(data: dict) -> Optional[dict]:
        with Session(engine) as session:
            try:
                model = ResearchCredit()
                ResearchCreditService._apply_values(model, data)
                model.Id = None
                model.CreateTime = datetime.now()
                model.DeleteTime = None
                session.add(model)
                session.flush()
                result = ResearchCreditService._to_dict(model)
                session.commit()
                return result
            except Exception:
                session.rollback()
                raise

    @staticmethod
    def update(data: dict) -> Optional[dict]:
        credit_id = data.get("id") or data.get("Id")
        if not credit_id:
            return None

        with Session(engine) as session:
            try:
                model = (
                    session.query(ResearchCredit)
                    .filter(ResearchCredit.Id == int(credit_id), ResearchCredit.DeleteTime.is_(None))
                    .first()
                )
                if not model:
                    return None

                ResearchCreditService._apply_values(model, data)
                model.UpdateTime = datetime.now()
                session.flush()
                result = ResearchCreditService._to_dict(model)
                session.commit()
                return result
            except Exception:
                session.rollback()
                raise

    @staticmethod
    def delete(credit_id: int) -> bool:
        with Session(engine) as session:
            try:
                model = (
                    session.query(ResearchCredit)
                    .filter(ResearchCredit.Id == int(credit_id), ResearchCredit.DeleteTime.is_(None))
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
