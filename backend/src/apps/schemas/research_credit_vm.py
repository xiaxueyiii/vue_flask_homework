from typing import Optional

from apps.schemas.common import BaseResponse, Field


class ResearchCreditResp(BaseResponse):
    id: Optional[int] = Field(default=None, alias="id")
    teacherName: Optional[str] = Field(default=None, alias="teacherName")
    creditType: Optional[str] = Field(default=None, alias="creditType")
    sourceTitle: Optional[str] = Field(default=None, alias="sourceTitle")
    creditScore: Optional[float] = Field(default=None, alias="creditScore")
    creditDate: Optional[str] = Field(default=None, alias="creditDate")
    auditStatus: Optional[str] = Field(default=None, alias="auditStatus")
    remark: Optional[str] = Field(default=None, alias="remark")
    createBy: Optional[str] = Field(default=None, alias="createBy")
    updateBy: Optional[str] = Field(default=None, alias="updateBy")
    createTime: Optional[str] = Field(default=None, alias="createTime")
    updateTime: Optional[str] = Field(default=None, alias="updateTime")
    deleteTime: Optional[str] = Field(default=None, alias="deleteTime")
