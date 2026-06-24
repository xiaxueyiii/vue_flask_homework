from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, DECIMAL, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from db.models.base import Base


class ResearchPaper(Base):
    """科研论文表."""

    __tablename__ = "research_paper"
    __table_args__ = {"comment": "科研论文表"}

    Id: Mapped[int] = mapped_column("Id", Integer, primary_key=True, autoincrement=True, comment="论文ID")
    Title: Mapped[Optional[str]] = mapped_column("Title", String(245), nullable=True, comment="论文题目")
    Author: Mapped[Optional[str]] = mapped_column("Author", String(45), nullable=True, comment="作者")
    Type: Mapped[Optional[str]] = mapped_column("Type", String(45), nullable=True, comment="论文类型")
    Code: Mapped[Optional[str]] = mapped_column("Code", String(45), nullable=True, comment="论文编号")
    PublishDate: Mapped[Optional[datetime]] = mapped_column("PublishDate", DateTime, nullable=True, comment="发表日期")
    Journal: Mapped[Optional[str]] = mapped_column("Journal", String(255), nullable=True, comment="期刊或会议")
    Orgnization: Mapped[Optional[str]] = mapped_column("Orgnization", String(45), nullable=True, comment="所属单位")
    Level: Mapped[Optional[str]] = mapped_column("Level", String(45), nullable=True, comment="论文级别")
    Status: Mapped[Optional[str]] = mapped_column("Status", String(32), nullable=True, comment="状态")
    CreditScore: Mapped[Optional[float]] = mapped_column(
        "CreditScore", DECIMAL(10, 2), nullable=True, comment="业绩点"
    )
    Remark: Mapped[Optional[str]] = mapped_column("Remark", String(255), nullable=True, comment="备注")
    CreateBy: Mapped[Optional[str]] = mapped_column("CreateBy", String(64), nullable=True, comment="创建者")
    CreateTime: Mapped[Optional[datetime]] = mapped_column("CreateTime", DateTime, nullable=True, comment="创建时间")
    UpdateBy: Mapped[Optional[str]] = mapped_column("UpdateBy", String(64), nullable=True, comment="更新者")
    UpdateTime: Mapped[Optional[datetime]] = mapped_column("UpdateTime", DateTime, nullable=True, comment="更新时间")
    DeleteTime: Mapped[Optional[datetime]] = mapped_column("DeleteTime", DateTime, nullable=True, comment="删除时间")
