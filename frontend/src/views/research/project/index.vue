<!-- 科研项目管理 -->
<template>
  <div class="app-container">
    <el-card shadow="always">
      <el-form
        :model="queryParams"
        ref="queryForm"
        :inline="true"
        label-width="80px"
      >
        <el-form-item label="项目名称" prop="prjName">
          <el-input
            v-model="queryParams.prjName"
            placeholder="请输入项目名称"
            clearable
            size="small"
            style="width: 220px"
            @keyup.enter="handleQuery"
          />
        </el-form-item>
        <el-form-item label="项目编号" prop="prjCode">
          <el-input
            v-model="queryParams.prjCode"
            placeholder="请输入项目编号"
            clearable
            size="small"
            style="width: 220px"
            @keyup.enter="handleQuery"
          />
        </el-form-item>
        <el-form-item label="负责人" prop="manager">
          <el-input
            v-model="queryParams.manager"
            placeholder="请输入负责人"
            clearable
            size="small"
            style="width: 220px"
            @keyup.enter="handleQuery"
          />
        </el-form-item>
        <el-form-item label="项目状态" prop="prjStatus">
          <el-select
            v-model="queryParams.prjStatus"
            placeholder="请选择状态"
            clearable
            size="small"
            style="width: 180px"
          >
            <el-option
              v-for="item in projectStatusOptions"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button
            type="primary"
            icon="el-icon-search"
            size="mini"
            @click="handleQuery"
          >搜索</el-button>
          <el-button
            icon="el-icon-refresh"
            size="mini"
            @click="resetQuery"
          >重置</el-button>
        </el-form-item>
      </el-form>

      <el-row :gutter="10" class="mb8">
        <el-col :span="1.5">
          <el-button
            type="primary"
            plain
            icon="el-icon-plus"
            size="mini"
            @click="onOpenAddModule"
          >新增</el-button>
        </el-col>
        <el-col :span="1.5">
          <el-button
            type="danger"
            plain
            icon="el-icon-delete"
            size="mini"
            :disabled="multiple"
            @click="onTabelRowDel"
          >删除</el-button>
        </el-col>
      </el-row>

      <el-table
        v-loading="loading"
        :data="tableData"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column label="ID" align="center" prop="id" width="80" />
        <el-table-column label="项目名称" align="center" prop="prjName" min-width="140" />
        <el-table-column label="项目编号" align="center" prop="prjCode" min-width="120" />
        <el-table-column label="项目状态" align="center" prop="prjStatus" width="110">
          <template #default="scope">
            <el-tag :type="statusTagType(scope.row.prjStatus)" disable-transitions>
              {{ formatStatus(scope.row.prjStatus) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="负责人" align="center" prop="manager" width="120" />
        <el-table-column label="经费" align="center" prop="money" width="110">
          <template #default="scope">
            {{ moneyFormat(scope.row.money) }}
          </template>
        </el-table-column>
        <el-table-column label="开始日期" align="center" prop="startDate" width="120">
          <template #default="scope">
            {{ dateFormat(scope.row.startDate) }}
          </template>
        </el-table-column>
        <el-table-column label="结束日期" align="center" prop="endDate" width="120">
          <template #default="scope">
            {{ dateFormat(scope.row.endDate) }}
          </template>
        </el-table-column>
        <el-table-column label="项目描述" align="center" prop="prjDesc" min-width="180" show-overflow-tooltip />
        <!-- 新增测试列：只在前端表格中展示，不连接后端数据库 -->
        <el-table-column label="修改测试xxx" align="center" width="120" />
        <!-- 新增测试列结束 -->
        <el-table-column
          label="操作"
          align="center"
          width="150"
          class-name="small-padding fixed-width"
        >
          <template #default="scope">
            <el-button
              size="mini"
              type="text"
              icon="el-icon-edit"
              @click="onOpenEditModule(scope.row)"
            >修改</el-button>
            <el-button
              size="mini"
              type="text"
              icon="el-icon-delete"
              @click="onTabelRowDel(scope.row)"
            >删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <div v-show="total > 0">
        <el-divider></el-divider>
        <el-pagination
          background
          :total="total"
          :current-page="queryParams.pageNum"
          :page-size="queryParams.pageSize"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </el-card>

    <EditModule ref="editModuleRef" :title="title" />
  </div>
</template>

<script lang="ts">
import {
  ref,
  toRefs,
  reactive,
  onMounted,
  getCurrentInstance,
  onUnmounted,
} from "vue";
import { ElMessageBox, ElMessage } from "element-plus";
import { listProjectInfo, deleteProjectInfo } from "/@/api/research/project";
import EditModule from "./component/editModule.vue";

export default {
  name: "researchProject",
  components: { EditModule },
  setup() {
    const { proxy } = getCurrentInstance() as any;
    const editModuleRef = ref();
    const state = reactive({
      loading: true,
      ids: [] as Array<number>,
      single: true,
      multiple: true,
      title: "",
      tableData: [],
      total: 0,
      projectStatusOptions: [
        { label: "正常", value: "正常" },
        { label: "暂停", value: "暂停" },
        { label: "已结题", value: "已结题" },
      ],
      queryParams: {
        pageNum: 1,
        pageSize: 10,
        prjName: undefined,
        prjCode: undefined,
        manager: undefined,
        prjStatus: undefined,
      },
    });

    const handleQuery = () => {
      state.loading = true;
      listProjectInfo(state.queryParams).then((response: any) => {
        state.tableData = response.data?.data || [];
        state.total = response.data?.total || 0;
        state.loading = false;
      }).catch(() => {
        state.loading = false;
        ElMessage.error("查询科研项目失败");
      });
    };

    const resetQuery = () => {
      state.queryParams.pageNum = 1;
      state.queryParams.prjName = undefined;
      state.queryParams.prjCode = undefined;
      state.queryParams.manager = undefined;
      state.queryParams.prjStatus = undefined;
      handleQuery();
    };

    const handleCurrentChange = (val: number) => {
      state.queryParams.pageNum = val;
      handleQuery();
    };

    const handleSizeChange = (val: number) => {
      state.queryParams.pageSize = val;
      state.queryParams.pageNum = 1;
      handleQuery();
    };

    const onOpenAddModule = () => {
      state.title = "添加科研项目";
      editModuleRef.value.openDialog({});
    };

    const onOpenEditModule = (row: object) => {
      state.title = "修改科研项目";
      editModuleRef.value.openDialog(row);
    };

    const onTabelRowDel = (row?: any) => {
      const ids = row?.id ? [row.id] : state.ids;
      if (ids.length === 0) {
        ElMessage.warning("请选择要删除的科研项目");
        return;
      }

      const msg = row?.id
        ? `是否确认删除项目"${row.prjName || row.id}"?`
        : `是否确认删除选中的${ids.length}个项目?`;

      ElMessageBox({
        message: msg,
        title: "警告",
        showCancelButton: true,
        confirmButtonText: "确定",
        cancelButtonText: "取消",
        type: "warning",
      }).then(() => {
        deleteProjectInfo(ids).then(() => {
          ElMessage.success("删除成功");
          handleQuery();
        });
      });
    };

    const handleSelectionChange = (selection: any) => {
      state.ids = selection.map((item: any) => item.id);
      state.single = selection.length !== 1;
      state.multiple = !selection.length;
    };

    const formatStatus = (status: string) => {
      return status || "未设置";
    };

    const statusTagType = (status: string) => {
      if (status === "暂停") return "warning";
      if (status === "已结题") return "info";
      return status ? "success" : "danger";
    };

    const moneyFormat = (money: any) => {
      const value = Number(money);
      return Number.isFinite(value) ? value.toFixed(2) : "0.00";
    };

    const dateFormat = (date: string) => {
      if (!date) return "";
      return date.slice(0, 10);
    };

    onMounted(() => {
      handleQuery();
      proxy.mittBus.on("onEditProjectModule", () => {
        handleQuery();
      });
    });

    onUnmounted(() => {
      proxy.mittBus.off("onEditProjectModule");
    });

    return {
      editModuleRef,
      handleSelectionChange,
      handleQuery,
      handleCurrentChange,
      handleSizeChange,
      resetQuery,
      onOpenAddModule,
      onOpenEditModule,
      onTabelRowDel,
      formatStatus,
      statusTagType,
      moneyFormat,
      dateFormat,
      ...toRefs(state),
    };
  },
};
</script>
