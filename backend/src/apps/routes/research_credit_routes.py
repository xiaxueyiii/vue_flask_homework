from logging import getLogger

from flask import request

from apps import DDetBlueprint
from apps.schemas.common import CommonResponse, PageResponse
from apps.schemas.research_credit_vm import ResearchCreditResp
from db.services.research_credit_service import ResearchCreditService

logger = getLogger(__name__)

research_credit_bp = DDetBlueprint("research_credit", __name__, url_prefix="/ResearchCredit")


def _parse_ids(data):
    if data is None or data == "":
        return None, "Request body is empty"
    if isinstance(data, int):
        return [data], None
    if isinstance(data, str):
        try:
            return [int(item) for item in data.split(",") if item.strip()], None
        except ValueError:
            return None, "Ids must be integers"
    if isinstance(data, list):
        try:
            return [int(item) for item in data], None
        except (TypeError, ValueError):
            return None, "Ids must be integers"
    return None, "Ids must be an integer or integer array"


@research_credit_bp.route("/list", methods=["GET"])
def list_research_credit():
    page_num = request.args.get("pageNum", default=1, type=int)
    page_size = request.args.get("pageSize", default=10, type=int)

    filters = {}
    for key in ("teacherName", "creditType", "sourceTitle", "auditStatus"):
        value = request.args.get(key, default=None, type=str)
        if value and value.strip():
            filters[key] = value.strip()

    total, rows = ResearchCreditService.list_research_credit(filters, page_num, page_size)
    data = [ResearchCreditResp.model_validate(item) for item in rows]
    return PageResponse.success(total=total, page_num=page_num, page_size=page_size, data_list=data)


@research_credit_bp.route("/detail", methods=["GET"])
def detail_research_credit():
    credit_id = request.args.get("Id", default=None, type=int)
    if not credit_id:
        return CommonResponse.fail(message="Id is required")

    data = ResearchCreditService.get_by_id(credit_id)
    if not data:
        return CommonResponse.fail(message="ResearchCredit not found")
    return CommonResponse.success(ResearchCreditResp.model_validate(data))


@research_credit_bp.route("/add", methods=["POST"])
def add_research_credit():
    data = request.get_json() or {}
    result = ResearchCreditService.add(data)
    if not result:
        return CommonResponse.fail(message="Add failed")

    logger.info("Added ResearchCredit: %s", result.get("id"))
    return CommonResponse.success(ResearchCreditResp.model_validate(result))


@research_credit_bp.route("/update", methods=["POST"])
def update_research_credit():
    data = request.get_json() or {}
    if not data.get("id") and not data.get("Id"):
        return CommonResponse.fail(message="id is required")

    result = ResearchCreditService.update(data)
    if not result:
        return CommonResponse.fail(message="ResearchCredit not found")

    logger.info("Updated ResearchCredit: %s", result.get("id"))
    return CommonResponse.success(ResearchCreditResp.model_validate(result))


@research_credit_bp.route("/delete", methods=["POST"])
def delete_research_credit():
    id_list, error = _parse_ids(request.get_json())
    if error:
        return CommonResponse.fail(message=error)

    deleted_count = 0
    failed_ids = []
    for credit_id in id_list:
        if ResearchCreditService.delete(credit_id):
            deleted_count += 1
        else:
            failed_ids.append(credit_id)

    return CommonResponse.success(
        data={"deletedCount": deleted_count, "failedIds": failed_ids, "totalIds": len(id_list)},
        message=f"Deleted {deleted_count} records",
    )
