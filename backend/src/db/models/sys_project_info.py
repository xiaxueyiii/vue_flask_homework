"""项目信息表ORM模型"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, BigInteger, DECIMAL, DateTime
from db.models.base import Base  # 确保存在基类文件 db/base.py（内容见下方补充）

class ProjectInfo(Base):
    __tablename__ = "project_info"  # 严格匹配数据库表名

    # 字段定义（与MySQL表完全对齐）
    Id = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    PrjName = Column(String(45), nullable=True, comment="项目名称")
    PrjCode = Column(String(100), nullable=True, comment="项目编码")
    PrjType = Column(BigInteger, nullable=True, comment="项目类型")
    PrjStatus = Column(String(45), nullable=True, comment="项目状态")
    PrjDesc = Column(String(245), nullable=True, comment="项目描述")
    StartDate = Column(DateTime, nullable=True, comment="开始日期")
    EndDate = Column(DateTime, nullable=True, comment="结束日期")
    Manager = Column(String(45), nullable=True, comment="负责人")
    Money = Column(DECIMAL(10, 0), nullable=True, comment="项目金额")
    Remark = Column(String(245), nullable=True, comment="备注")
    CreateBy = Column(String(45), nullable=True, comment="创建人")
    UpdateBy = Column(String(45), nullable=True, comment="更新人")
    CreateTime = Column(DateTime, nullable=True, comment="创建时间")
    UpdateTime = Column(DateTime, nullable=True, comment="更新时间")
    DeleteTime = Column(DateTime, nullable=True, comment="删除时间（软删）")

    def __repr__(self):
        return f"<ProjectInfo(Id={self.Id}, PrjName='{self.PrjName}', PrjCode='{self.PrjCode}')>"