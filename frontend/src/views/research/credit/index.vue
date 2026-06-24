<template>
	<div class="app-container research-credit-container">
		<el-card shadow="always">
			<el-form :model="queryParams" ref="queryFormRef" :inline="true" label-width="80px">
				<el-form-item label="教师姓名" prop="teacherName">
					<el-input
						v-model="queryParams.teacherName"
						placeholder="请输入教师姓名"
						clearable
						size="small"
						style="width: 180px"
						@keyup.enter="handleQuery"
					/>
				</el-form-item>
				<el-form-item label="成果类型" prop="creditType">
					<el-select v-model="queryParams.creditType" placeholder="请选择类型" clearable size="small" style="width: 160px">
						<el-option v-for="item in creditTypeOptions" :key="item.value" :label="item.label" :value="item.value" />
					</el-select>
				</el-form-item>
				<el-form-item label="成果名称" prop="sourceTitle">
					<el-input
						v-model="queryParams.sourceTitle"
						placeholder="请输入成果名称"
						clearable
						size="small"
						style="width: 220px"
						@keyup.enter="handleQuery"
					/>
				</el-form-item>
				<el-form-item label="审核状态" prop="auditStatus">
					<el-select v-model="queryParams.auditStatus" placeholder="请选择状态" clearable size="small" style="width: 150px">
						<el-option v-for="item in auditStatusOptions" :key="item.value" :label="item.label" :value="item.value" />
					</el-select>
				</el-form-item>
				<el-form-item>
					<el-button type="primary" icon="el-icon-search" size="mini" @click="handleQuery">搜索</el-button>
					<el-button icon="el-icon-refresh" size="mini" @click="resetQuery">重置</el-button>
				</el-form-item>
			</el-form>

			<el-row :gutter="10" class="mb8">
				<el-col :span="1.5">
					<el-button type="primary" plain icon="el-icon-plus" size="mini" @click="openAddDialog">新增</el-button>
				</el-col>
				<el-col :span="1.5">
					<el-button type="danger" plain icon="el-icon-delete" size="mini" :disabled="multiple" @click="handleDelete">
						删除
					</el-button>
				</el-col>
			</el-row>

			<el-table v-loading="loading" :data="tableData" @selection-change="handleSelectionChange">
				<el-table-column type="selection" width="55" align="center" />
				<el-table-column label="ID" align="center" prop="id" width="80" />
				<el-table-column label="教师姓名" align="center" prop="teacherName" width="120" />
				<el-table-column label="成果类型" align="center" prop="creditType" width="110" />
				<el-table-column label="成果名称" align="center" prop="sourceTitle" min-width="220" show-overflow-tooltip />
				<el-table-column label="业绩点" align="center" prop="creditScore" width="100">
					<template #default="scope">{{ scoreFormat(scope.row.creditScore) }}</template>
				</el-table-column>
				<el-table-column label="认定日期" align="center" prop="creditDate" width="120">
					<template #default="scope">{{ dateFormat(scope.row.creditDate) }}</template>
				</el-table-column>
				<el-table-column label="审核状态" align="center" prop="auditStatus" width="110">
					<template #default="scope">
						<el-tag :type="statusTagType(scope.row.auditStatus)" disable-transitions>
							{{ scope.row.auditStatus || '未设置' }}
						</el-tag>
					</template>
				</el-table-column>
				<el-table-column label="备注" align="center" prop="remark" min-width="140" show-overflow-tooltip />
				<el-table-column label="操作" align="center" width="150" class-name="small-padding fixed-width">
					<template #default="scope">
						<el-button size="mini" type="text" icon="el-icon-edit" @click="openEditDialog(scope.row)">修改</el-button>
						<el-button size="mini" type="text" icon="el-icon-delete" @click="handleDelete(scope.row)">删除</el-button>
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

		<el-dialog v-model="dialogVisible" :title="dialogTitle" width="720px">
			<el-form :model="ruleForm" :rules="ruleRules" ref="ruleFormRef" size="small" label-width="90px">
				<el-row :gutter="35">
					<el-col :span="12" class="mb20">
						<el-form-item label="教师姓名" prop="teacherName">
							<el-input v-model="ruleForm.teacherName" placeholder="请输入教师姓名" maxlength="128" />
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="成果类型" prop="creditType">
							<el-select v-model="ruleForm.creditType" placeholder="请选择成果类型" style="width: 100%">
								<el-option v-for="item in creditTypeOptions" :key="item.value" :label="item.label" :value="item.value" />
							</el-select>
						</el-form-item>
					</el-col>
					<el-col :span="24" class="mb20">
						<el-form-item label="成果名称" prop="sourceTitle">
							<el-input v-model="ruleForm.sourceTitle" placeholder="请输入成果名称" maxlength="255" />
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="业绩点" prop="creditScore">
							<el-input-number
								v-model="ruleForm.creditScore"
								controls-position="right"
								:min="0"
								:precision="2"
								style="width: 100%"
							/>
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="认定日期" prop="creditDate">
							<el-date-picker
								v-model="ruleForm.creditDate"
								type="date"
								value-format="YYYY-MM-DD"
								placeholder="请选择认定日期"
								style="width: 100%"
							/>
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="审核状态" prop="auditStatus">
							<el-select v-model="ruleForm.auditStatus" placeholder="请选择审核状态" style="width: 100%">
								<el-option v-for="item in auditStatusOptions" :key="item.value" :label="item.label" :value="item.value" />
							</el-select>
						</el-form-item>
					</el-col>
					<el-col :span="24" class="mb20">
						<el-form-item label="备注" prop="remark">
							<el-input v-model="ruleForm.remark" type="textarea" placeholder="请输入备注" maxlength="255" />
						</el-form-item>
					</el-col>
				</el-row>
			</el-form>
			<template #footer>
				<span class="dialog-footer">
					<el-button size="small" @click="closeDialog">取消</el-button>
					<el-button type="primary" size="small" @click="submitForm">保存</el-button>
				</span>
			</template>
		</el-dialog>
	</div>
</template>

<script lang="ts">
import { reactive, toRefs, ref, unref, onMounted, nextTick } from 'vue';
import { ElMessage, ElMessageBox } from 'element-plus';
import { addResearchCredit, deleteResearchCredit, listResearchCredit, updateResearchCredit } from '/@/api/research/credit';

const defaultForm = () => ({
	id: 0,
	teacherName: '',
	creditType: '论文',
	sourceTitle: '',
	creditScore: 0,
	creditDate: '',
	auditStatus: '待审核',
	remark: '',
});

export default {
	name: 'researchCredit',
	setup() {
		const ruleFormRef = ref<HTMLElement | null>(null);
		const state = reactive({
			loading: true,
			ids: [] as Array<number>,
			multiple: true,
			dialogVisible: false,
			dialogTitle: '',
			tableData: [] as any[],
			total: 0,
			creditTypeOptions: [
				{ label: '论文', value: '论文' },
				{ label: '项目', value: '项目' },
				{ label: '获奖', value: '获奖' },
				{ label: '专利', value: '专利' },
				{ label: '其他', value: '其他' },
			],
			auditStatusOptions: [
				{ label: '待审核', value: '待审核' },
				{ label: '已确认', value: '已确认' },
				{ label: '已退回', value: '已退回' },
			],
			queryParams: {
				pageNum: 1,
				pageSize: 10,
				teacherName: undefined,
				creditType: undefined,
				sourceTitle: undefined,
				auditStatus: undefined,
			},
			ruleForm: defaultForm() as any,
			ruleRules: {
				teacherName: [{ required: true, message: '教师姓名不能为空', trigger: 'blur' }],
				sourceTitle: [{ required: true, message: '成果名称不能为空', trigger: 'blur' }],
			},
		});

		const handleQuery = () => {
			state.loading = true;
			listResearchCredit(state.queryParams)
				.then((response: any) => {
					state.tableData = response.data?.data || [];
					state.total = response.data?.total || 0;
					state.loading = false;
				})
				.catch(() => {
					state.loading = false;
					ElMessage.error('查询科研业绩点失败');
				});
		};

		const resetQuery = () => {
			state.queryParams.pageNum = 1;
			state.queryParams.teacherName = undefined;
			state.queryParams.creditType = undefined;
			state.queryParams.sourceTitle = undefined;
			state.queryParams.auditStatus = undefined;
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

		const normalizeDate = (date: any) => {
			if (!date) return '';
			return String(date).slice(0, 10);
		};

		const openAddDialog = () => {
			state.dialogTitle = '添加科研业绩点';
			state.ruleForm = defaultForm();
			state.dialogVisible = true;
			nextTick(() => (unref(ruleFormRef) as any)?.clearValidate());
		};

		const openEditDialog = (row: any) => {
			state.dialogTitle = '修改科研业绩点';
			state.ruleForm = {
				...defaultForm(),
				...row,
				creditDate: normalizeDate(row.creditDate),
				creditScore: row.creditScore === null || row.creditScore === undefined ? 0 : Number(row.creditScore),
			};
			state.dialogVisible = true;
			nextTick(() => (unref(ruleFormRef) as any)?.clearValidate());
		};

		const closeDialog = () => {
			state.dialogVisible = false;
		};

		const submitForm = () => {
			const formWrap = unref(ruleFormRef) as any;
			if (!formWrap) return;
			formWrap.validate((valid: boolean) => {
				if (!valid) return;
				const request = state.ruleForm.id ? updateResearchCredit(state.ruleForm) : addResearchCredit(state.ruleForm);
				request.then(() => {
					ElMessage.success(state.ruleForm.id ? '修改成功' : '新增成功');
					state.dialogVisible = false;
					handleQuery();
				});
			});
		};

		const handleDelete = (row?: any) => {
			const ids = row?.id ? [row.id] : state.ids;
			if (ids.length === 0) {
				ElMessage.warning('请选择要删除的科研业绩点');
				return;
			}
			const msg = row?.id ? `是否确认删除"${row.sourceTitle || row.id}"?` : `是否确认删除选中的${ids.length}条业绩点?`;
			ElMessageBox({
				message: msg,
				title: '警告',
				showCancelButton: true,
				confirmButtonText: '确定',
				cancelButtonText: '取消',
				type: 'warning',
			}).then(() => {
				deleteResearchCredit(ids).then(() => {
					ElMessage.success('删除成功');
					handleQuery();
				});
			});
		};

		const handleSelectionChange = (selection: any[]) => {
			state.ids = selection.map((item: any) => item.id);
			state.multiple = !selection.length;
		};

		const statusTagType = (status: string) => {
			if (status === '待审核') return 'warning';
			if (status === '已退回') return 'danger';
			return status ? 'success' : 'info';
		};

		const scoreFormat = (score: any) => {
			const value = Number(score);
			return Number.isFinite(value) ? value.toFixed(2) : '0.00';
		};

		const dateFormat = (date: string) => {
			if (!date) return '';
			return date.slice(0, 10);
		};

		onMounted(() => {
			handleQuery();
		});

		return {
			ruleFormRef,
			handleSelectionChange,
			handleQuery,
			handleCurrentChange,
			handleSizeChange,
			resetQuery,
			openAddDialog,
			openEditDialog,
			closeDialog,
			submitForm,
			handleDelete,
			statusTagType,
			scoreFormat,
			dateFormat,
			...toRefs(state),
		};
	},
};
</script>
