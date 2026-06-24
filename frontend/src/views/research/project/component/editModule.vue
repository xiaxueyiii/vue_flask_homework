<template>
  <div class="research-project-edit-container">
    <el-dialog v-model="isShowDialog" width="720px">
      <template #title>
        <div
          style="font-size: large"
          v-drag="[
            '.research-project-edit-container .el-dialog',
            '.research-project-edit-container .el-dialog__header'
          ]"
        >{{ title }}</div>
      </template>

      <el-form
        :model="ruleForm"
        size="small"
        :rules="ruleRules"
        ref="ruleFormRef"
        label-width="90px"
      >
        <el-row :gutter="35">
          <el-col :span="12" class="mb20">
            <el-form-item label="项目名称" prop="prjName">
              <el-input
                v-model="ruleForm.prjName"
                placeholder="请输入项目名称"
                maxlength="45"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12" class="mb20">
            <el-form-item label="项目编号" prop="prjCode">
              <el-input
                v-model="ruleForm.prjCode"
                placeholder="请输入项目编号"
                maxlength="100"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12" class="mb20">
            <el-form-item label="项目状态" prop="prjStatus">
              <el-select
                v-model="ruleForm.prjStatus"
                placeholder="请选择项目状态"
                style="width: 100%"
              >
                <el-option
                  v-for="item in projectStatusOptions"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12" class="mb20">
            <el-form-item label="负责人" prop="manager">
              <el-input
                v-model="ruleForm.manager"
                placeholder="请输入负责人"
                maxlength="45"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12" class="mb20">
            <el-form-item label="开始日期" prop="startDate">
              <el-date-picker
                v-model="ruleForm.startDate"
                type="date"
                value-format="YYYY-MM-DD"
                placeholder="请选择开始日期"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12" class="mb20">
            <el-form-item label="结束日期" prop="endDate">
              <el-date-picker
                v-model="ruleForm.endDate"
                type="date"
                value-format="YYYY-MM-DD"
                placeholder="请选择结束日期"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12" class="mb20">
            <el-form-item label="项目经费" prop="money">
              <el-input-number
                v-model="ruleForm.money"
                controls-position="right"
                :min="0"
                :precision="2"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="24" class="mb20">
            <el-form-item label="项目描述" prop="prjDesc">
              <el-input
                v-model="ruleForm.prjDesc"
                type="textarea"
                placeholder="请输入项目描述"
                maxlength="245"
              />
            </el-form-item>
          </el-col>
          <el-col :span="24" class="mb20">
            <el-form-item label="备注" prop="remark">
              <el-input
                v-model="ruleForm.remark"
                type="textarea"
                placeholder="请输入备注"
                maxlength="245"
              />
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>

      <template #footer>
        <span class="dialog-footer">
          <el-button @click="onCancel" size="small">取 消</el-button>
          <el-button type="primary" @click="onSubmit" size="small">保 存</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script lang="ts">
import { reactive, toRefs, ref, unref, getCurrentInstance } from "vue";
import { ElMessage } from "element-plus";
import { addProjectInfo, updateProjectInfo } from "/@/api/research/project";

export default {
  name: "researchProjectEditModule",
  props: {
    title: {
      type: String,
      default: () => "",
    },
  },
  setup() {
    const { proxy } = getCurrentInstance() as any;
    const ruleFormRef = ref<HTMLElement | null>(null);
    const state = reactive({
      isShowDialog: false,
      projectStatusOptions: [
        { label: "正常", value: "正常" },
        { label: "暂停", value: "暂停" },
        { label: "已结题", value: "已结题" },
      ],
      ruleForm: {
        id: 0,
        prjName: "",
        prjCode: "",
        prjType: undefined,
        prjStatus: "正常",
        prjDesc: "",
        startDate: "",
        endDate: "",
        manager: "",
        money: 0,
        remark: "",
      } as any,
      ruleRules: {
        prjName: [
          { required: true, message: "项目名称不能为空", trigger: "blur" },
        ],
        prjCode: [
          { required: true, message: "项目编号不能为空", trigger: "blur" },
        ],
      },
    });

    const initForm = () => {
      state.ruleForm.id = 0;
      state.ruleForm.prjName = "";
      state.ruleForm.prjCode = "";
      state.ruleForm.prjType = undefined;
      state.ruleForm.prjStatus = "正常";
      state.ruleForm.prjDesc = "";
      state.ruleForm.startDate = "";
      state.ruleForm.endDate = "";
      state.ruleForm.manager = "";
      state.ruleForm.money = 0;
      state.ruleForm.remark = "";
    };

    const normalizeDate = (date: any) => {
      if (!date) return "";
      return String(date).slice(0, 10);
    };

    const openDialog = (row: any) => {
      initForm();
      if (row && row.id) {
        state.ruleForm.id = row.id;
        state.ruleForm.prjName = row.prjName || "";
        state.ruleForm.prjCode = row.prjCode || "";
        state.ruleForm.prjType = row.prjType;
        state.ruleForm.prjStatus = row.prjStatus || "正常";
        state.ruleForm.prjDesc = row.prjDesc || "";
        state.ruleForm.startDate = normalizeDate(row.startDate);
        state.ruleForm.endDate = normalizeDate(row.endDate);
        state.ruleForm.manager = row.manager || "";
        state.ruleForm.money = row.money === null || row.money === undefined ? 0 : Number(row.money);
        state.ruleForm.remark = row.remark || "";
      }
      state.isShowDialog = true;
    };

    const closeDialog = (refresh?: boolean) => {
      state.isShowDialog = false;
      if (refresh) {
        proxy.mittBus.emit("onEditProjectModule");
      }
    };

    const onCancel = () => {
      closeDialog();
    };

    const onSubmit = () => {
      const formWrap = unref(ruleFormRef) as any;
      if (!formWrap) return;
      formWrap.validate((valid: boolean) => {
        if (!valid) return;
        const request = state.ruleForm.id
          ? updateProjectInfo(state.ruleForm)
          : addProjectInfo(state.ruleForm);
        request.then(() => {
          ElMessage.success(state.ruleForm.id ? "修改成功" : "新增成功");
          closeDialog(true);
        });
      });
    };

    return {
      ruleFormRef,
      openDialog,
      closeDialog,
      onCancel,
      initForm,
      onSubmit,
      ...toRefs(state),
    };
  },
};
</script>
