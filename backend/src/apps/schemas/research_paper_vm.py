from typing import Optional

from apps.schemas.common import BaseResponse, Field


class ResearchPaperResp(BaseResponse):
    id: Optional[int] = Field(default=None, alias="id")
    paperTitle: Optional[str] = Field(default=None, alias="paperTitle")
    author: Optional[str] = Field(default=None, alias="author")
    journal: Optional[str] = Field(default=None, alias="journal")
    paperType: Optional[str] = Field(default=None, alias="paperType")
    paperCode: Optional[str] = Field(default=None, alias="paperCode")
    organization: Optional[str] = Field(default=None, alias="organization")
    publishDate: Optional[str] = Field(default=None, alias="publishDate")
    level: Optional[str] = Field(default=None, alias="level")
    status: Optional[str] = Field(default=None, alias="status")
    creditScore: Optional[float] = Field(default=None, alias="creditScore")
    remark: Optional[str] = Field(default=None, alias="remark")
    createBy: Optional[str] = Field(default=None, alias="createBy")
    updateBy: Optional[str] = Field(default=None, alias="updateBy")
    createTime: Optional[str] = Field(default=None, alias="createTime")
    updateTime: Optional[str] = Field(default=None, alias="updateTime")
    deleteTime: Optional[str] = Field(default=None, alias="deleteTime")
