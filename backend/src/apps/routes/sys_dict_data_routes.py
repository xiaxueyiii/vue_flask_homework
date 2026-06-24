from logging import getLogger

from flask import request

from apps import DDetBlueprint
from apps.schemas.common import CommonResponse
from db.services.sys_dict_data_service import SysDictDataService

logger = getLogger(__name__)

dict_data_bp = DDetBlueprint("sys_dict_data", __name__, url_prefix="/system/dict/data")


@dict_data_bp.route("/type", methods=["GET"])
def get_dict_data_by_type():
    dict_type = request.args.get("dictType", default="", type=str)
    result = SysDictDataService.get_dicts(dict_type)
    if result.get("code") != 200:
        logger.warning("Failed to fetch dict data for %s: %s", dict_type, result.get("msg"))
        return CommonResponse.fail(code=result.get("code", 500), message=result.get("msg", "获取字典失败"))

    return CommonResponse.success(result.get("data", []))
