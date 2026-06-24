from datetime import datetime
from typing import Optional

from sqlalchemy import BigInteger, DateTime, DECIMAL, String
from sqlalchemy.orm import Mapped, mapped_column

from db.models.base import Base


class ResearchCredit(Base):
    """科研业绩点表."""

    __tablename__ = "research_credit"
    __table_args__ = {"comment": "科研业绩点表"}

    Id: Mapped[int] = mapped_column("Id", BigInteger, primary_key=True, autoincrement=True, comment="业绩点ID")
    TeacherName: Mapped[Optional[str]] = mapped_column("TeacherName", String(128), nullable=True, comment="教师姓名")
    CreditType: Mapped[Optional[str]] = mapped_column("CreditType", String(64), nullable=True, comment="成果类型")
    SourceTitle: Mapped[Optional[str]] = mapped_column("SourceTitle", String(255), nullable=True, comment="成果名称")
    CreditScore: Mapped[Optional[float]] = mapped_column(
        "CreditScore", DECIMAL(10, 2), nullable=True, comment="业绩点"
    )
    CreditDate: Mapped[Optional[datetime]] = mapped_column("CreditDate", DateTime, nullable=True, comment="认定日期")
    AuditStatus: Mapped[Optional[str]] = mapped_column("AuditStatus", String(32), nullable=True, comment="审核状态")
    Remark: Mapped[Optional[str]] = mapped_column("Remark", String(255), nullable=True, comment="备注")
    CreateBy: Mapped[Optional[str]] = mapped_column("CreateBy", String(64), nullable=True, comment="创建者")
    CreateTime: Mapped[Optional[datetime]] = mapped_column("CreateTime", DateTime, nullable=True, comment="创建时间")
    UpdateBy: Mapped[Optional[str]] = mapped_column("UpdateBy", String(64), nullable=True, comment="更新者")
    UpdateTime: Mapped[Optional[datetime]] = mapped_column("UpdateTime", DateTime, nullable=True, comment="更新时间")
    DeleteTime: Mapped[Optional[datetime]] = mapped_column("DeleteTime", DateTime, nullable=True, comment="删除时间")
