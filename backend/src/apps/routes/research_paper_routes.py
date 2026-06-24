from logging import getLogger

from flask import request

from apps import DDetBlueprint
from apps.schemas.common import CommonResponse, PageResponse
from apps.schemas.research_paper_vm import ResearchPaperResp
from db.services.research_paper_service import ResearchPaperService

logger = getLogger(__name__)

research_paper_bp = DDetBlueprint("research_paper", __name__, url_prefix="/ResearchPaper")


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


@research_paper_bp.route("/list", methods=["GET"])
def list_research_paper():
    page_num = request.args.get("pageNum", default=1, type=int)
    page_size = request.args.get("pageSize", default=10, type=int)

    filters = {}
    for key in ("paperTitle", "author", "journal", "paperType", "level", "status"):
        value = request.args.get(key, default=None, type=str)
        if value and value.strip():
            filters[key] = value.strip()

    total, rows = ResearchPaperService.list_research_paper(filters, page_num, page_size)
    data = [ResearchPaperResp.model_validate(item) for item in rows]
    return PageResponse.success(total=total, page_num=page_num, page_size=page_size, data_list=data)


@research_paper_bp.route("/detail", methods=["GET"])
def detail_research_paper():
    paper_id = request.args.get("Id", default=None, type=int)
    if not paper_id:
        return CommonResponse.fail(message="Id is required")

    data = ResearchPaperService.get_by_id(paper_id)
    if not data:
        return CommonResponse.fail(message="ResearchPaper not found")
    return CommonResponse.success(ResearchPaperResp.model_validate(data))


@research_paper_bp.route("/add", methods=["POST"])
def add_research_paper():
    data = request.get_json() or {}
    result = ResearchPaperService.add(data)
    if not result:
        return CommonResponse.fail(message="Add failed")

    logger.info("Added ResearchPaper: %s", result.get("id"))
    return CommonResponse.success(ResearchPaperResp.model_validate(result))


@research_paper_bp.route("/update", methods=["POST"])
def update_research_paper():
    data = request.get_json() or {}
    if not data.get("id") and not data.get("Id"):
        return CommonResponse.fail(message="id is required")

    result = ResearchPaperService.update(data)
    if not result:
        return CommonResponse.fail(message="ResearchPaper not found")

    logger.info("Updated ResearchPaper: %s", result.get("id"))
    return CommonResponse.success(ResearchPaperResp.model_validate(result))


@research_paper_bp.route("/delete", methods=["POST"])
def delete_research_paper():
    id_list, error = _parse_ids(request.get_json())
    if error:
        return CommonResponse.fail(message=error)

    deleted_count = 0
    failed_ids = []
    for paper_id in id_list:
        if ResearchPaperService.delete(paper_id):
            deleted_count += 1
        else:
            failed_ids.append(paper_id)

    return CommonResponse.success(
        data={"deletedCount": deleted_count, "failedIds": failed_ids, "totalIds": len(id_list)},
        message=f"Deleted {deleted_count} records",
    )
