from typing import Optional

from apps.schemas.common import BaseResponse, Field


class ProjectInfoResp(BaseResponse):
    id: Optional[int] = Field(default=None, alias="id")
    prjName: Optional[str] = Field(default=None, alias="prjName")
    prjCode: Optional[str] = Field(default=None, alias="prjCode")
    prjType: Optional[int] = Field(default=None, alias="prjType")
    prjStatus: Optional[str] = Field(default=None, alias="prjStatus")
    prjDesc: Optional[str] = Field(default=None, alias="prjDesc")
    startDate: Optional[str] = Field(default=None, alias="startDate")
    endDate: Optional[str] = Field(default=None, alias="endDate")
    manager: Optional[str] = Field(default=None, alias="manager")
    money: Optional[float] = Field(default=None, alias="money")
    remark: Optional[str] = Field(default=None, alias="remark")
    createBy: Optional[str] = Field(default=None, alias="createBy")
    updateBy: Optional[str] = Field(default=None, alias="updateBy")
    createTime: Optional[str] = Field(default=None, alias="createTime")
    updateTime: Optional[str] = Field(default=None, alias="updateTime")
    deleteTime: Optional[str] = Field(default=None, alias="deleteTime")
