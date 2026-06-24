from logging import getLogger
from flask import request
from apps import DDetBlueprint
from apps.schemas.common import CommonResponse, PageResponse
from apps.schemas.project_info_vm import ProjectInfoResp
from db.services.project_info_service import ProjectInfoService

logger = getLogger(__name__)

project_info_bp = DDetBlueprint("project_info", __name__, url_prefix="/ProjectInfo")

@project_info_bp.route("/list", methods=["GET"])
def list_project_info():
    page_num = request.args.get("pageNum", default=1, type=int)
    page_size = request.args.get("pageSize", default=10, type=int)

    filters = {}
    for key in ("prjName", "prjCode", "manager", "prjStatus"):
        value = request.args.get(key, default=None, type=str)
        if value and value.strip():
            filters[key] = value.strip()

    total, rows = ProjectInfoService.list_project_info(filters, page_num, page_size)
    data = [ProjectInfoResp.model_validate(item) for item in rows]
    return PageResponse.success(total=total, page_num=page_num, page_size=page_size, data_list=data)


@project_info_bp.route("/detail", methods=["GET"])
def detail_project_info():
    project_id = request.args.get("Id", default=None, type=int)
    if not project_id:
        return CommonResponse.fail(message="Id is required")

    data = ProjectInfoService.get_by_id(project_id)
    if not data:
        return CommonResponse.fail(message="ProjectInfo not found")
    return CommonResponse.success(ProjectInfoResp.model_validate(data))


@project_info_bp.route("/add", methods=["POST"])
def add_project_info():
    data = request.get_json() or {}
    result = ProjectInfoService.add(data)
    if not result:
        return CommonResponse.fail(message="Add failed")

    logger.info("Added ProjectInfo: %s", result.get("id"))
    return CommonResponse.success(ProjectInfoResp.model_validate(result))


@project_info_bp.route("/update", methods=["POST"])
def update_project_info():
    data = request.get_json() or {}
    if not data.get("id") and not data.get("Id"):
        return CommonResponse.fail(message="id is required")

    result = ProjectInfoService.update(data)
    if not result:
        return CommonResponse.fail(message="ProjectInfo not found")

    logger.info("Updated ProjectInfo: %s", result.get("id"))
    return CommonResponse.success(ProjectInfoResp.model_validate(result))


@project_info_bp.route("/delete", methods=["POST"])
def delete_project_info():
    data = request.get_json()
    if data is None or data == "":
        return CommonResponse.fail(message="Request body is empty")

    id_list = []
    if isinstance(data, int):
        id_list = [data]
    elif isinstance(data, str):
        try:
            id_list = [int(item) for item in data.split(",") if item.strip()]
        except ValueError:
            return CommonResponse.fail(message="Ids must be integers")
    elif isinstance(data, list):
        try:
            id_list = [int(item) for item in data]
        except (TypeError, ValueError):
            return CommonResponse.fail(message="Ids must be integers")
    else:
        return CommonResponse.fail(message="Ids must be an integer or integer array")

    deleted_count = 0
    failed_ids = []
    for project_id in id_list:
        if ProjectInfoService.delete(project_id):
            deleted_count += 1
        else:
            failed_ids.append(project_id)

    return CommonResponse.success(
        data={"deletedCount": deleted_count, "failedIds": failed_ids, "totalIds": len(id_list)},
        message=f"Deleted {deleted_count} records",
    )
