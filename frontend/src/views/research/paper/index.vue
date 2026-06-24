<template>
	<div class="app-container research-paper-container">
		<el-card shadow="always">
			<el-form :model="queryParams" ref="queryFormRef" :inline="true" label-width="80px">
				<el-form-item label="论文题目" prop="paperTitle">
					<el-input
						v-model="queryParams.paperTitle"
						placeholder="请输入论文题目"
						clearable
						size="small"
						style="width: 220px"
						@keyup.enter="handleQuery"
					/>
				</el-form-item>
				<el-form-item label="作者" prop="author">
					<el-input
						v-model="queryParams.author"
						placeholder="请输入作者"
						clearable
						size="small"
						style="width: 180px"
						@keyup.enter="handleQuery"
					/>
				</el-form-item>
				<el-form-item label="论文类型" prop="paperType">
					<el-select v-model="queryParams.paperType" placeholder="请选择类型" clearable size="small" style="width: 160px">
						<el-option v-for="item in paperTypeOptions" :key="item.value" :label="item.label" :value="item.value" />
					</el-select>
				</el-form-item>
				<el-form-item label="状态" prop="status">
					<el-select v-model="queryParams.status" placeholder="请选择状态" clearable size="small" style="width: 150px">
						<el-option v-for="item in paperStatusOptions" :key="item.value" :label="item.label" :value="item.value" />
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
				<el-table-column label="论文题目" align="center" prop="paperTitle" min-width="220" show-overflow-tooltip />
				<el-table-column label="作者" align="center" prop="author" width="120" />
				<el-table-column label="期刊/会议" align="center" prop="journal" min-width="170" show-overflow-tooltip />
				<el-table-column label="类型" align="center" prop="paperType" width="110" />
				<el-table-column label="级别" align="center" prop="level" width="110" />
				<el-table-column label="状态" align="center" prop="status" width="100">
					<template #default="scope">
						<el-tag :type="statusTagType(scope.row.status)" disable-transitions>{{ scope.row.status || '未设置' }}</el-tag>
					</template>
				</el-table-column>
				<el-table-column label="发表日期" align="center" prop="publishDate" width="120">
					<template #default="scope">{{ dateFormat(scope.row.publishDate) }}</template>
				</el-table-column>
				<el-table-column label="业绩点" align="center" prop="creditScore" width="100">
					<template #default="scope">{{ scoreFormat(scope.row.creditScore) }}</template>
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

		<el-dialog v-model="dialogVisible" :title="dialogTitle" width="760px">
			<el-form :model="ruleForm" :rules="ruleRules" ref="ruleFormRef" size="small" label-width="90px">
				<el-row :gutter="35">
					<el-col :span="24" class="mb20">
						<el-form-item label="论文题目" prop="paperTitle">
							<el-input v-model="ruleForm.paperTitle" placeholder="请输入论文题目" maxlength="255" />
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="作者" prop="author">
							<el-input v-model="ruleForm.author" placeholder="请输入作者" maxlength="128" />
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="期刊/会议" prop="journal">
							<el-input v-model="ruleForm.journal" placeholder="请输入期刊或会议" maxlength="255" />
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="论文类型" prop="paperType">
							<el-select v-model="ruleForm.paperType" placeholder="请选择论文类型" style="width: 100%">
								<el-option v-for="item in paperTypeOptions" :key="item.value" :label="item.label" :value="item.value" />
							</el-select>
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="论文级别" prop="level">
							<el-select v-model="ruleForm.level" placeholder="请选择论文级别" style="width: 100%">
								<el-option v-for="item in levelOptions" :key="item.value" :label="item.label" :value="item.value" />
							</el-select>
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="发表日期" prop="publishDate">
							<el-date-picker
								v-model="ruleForm.publishDate"
								type="date"
								value-format="YYYY-MM-DD"
								placeholder="请选择发表日期"
								style="width: 100%"
							/>
						</el-form-item>
					</el-col>
					<el-col :span="12" class="mb20">
						<el-form-item label="状态" prop="status">
							<el-select v-model="ruleForm.status" placeholder="请选择状态" style="width: 100%">
								<el-option v-for="item in paperStatusOptions" :key="item.value" :label="item.label" :value="item.value" />
							</el-select>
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
import { addResearchPaper, deleteResearchPaper, listResearchPaper, updateResearchPaper } from '/@/api/research/paper';

const defaultForm = () => ({
	id: 0,
	paperTitle: '',
	author: '',
	journal: '',
	paperType: '期刊论文',
	publishDate: '',
	level: '普通',
	status: '已发表',
	creditScore: 0,
	remark: '',
});

export default {
	name: 'researchPaper',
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
			paperTypeOptions: [
				{ label: '期刊论文', value: '期刊论文' },
				{ label: '会议论文', value: '会议论文' },
				{ label: '学位论文', value: '学位论文' },
				{ label: '其他', value: '其他' },
			],
			levelOptions: [
				{ label: 'SCI', value: 'SCI' },
				{ label: 'EI', value: 'EI' },
				{ label: '北大核心', value: '北大核心' },
				{ label: '普通', value: '普通' },
			],
			paperStatusOptions: [
				{ label: '已发表', value: '已发表' },
				{ label: '录用', value: '录用' },
				{ label: '撰写中', value: '撰写中' },
			],
			queryParams: {
				pageNum: 1,
				pageSize: 10,
				paperTitle: undefined,
				author: undefined,
				paperType: undefined,
				status: undefined,
			},
			ruleForm: defaultForm() as any,
			ruleRules: {
				paperTitle: [{ required: true, message: '论文题目不能为空', trigger: 'blur' }],
				author: [{ required: true, message: '作者不能为空', trigger: 'blur' }],
			},
		});

		const handleQuery = () => {
			state.loading = true;
			listResearchPaper(state.queryParams)
				.then((response: any) => {
					state.tableData = response.data?.data || [];
					state.total = response.data?.total || 0;
					state.loading = false;
				})
				.catch(() => {
					state.loading = false;
					ElMessage.error('查询科研论文失败');
				});
		};

		const resetQuery = () => {
			state.queryParams.pageNum = 1;
			state.queryParams.paperTitle = undefined;
			state.queryParams.author = undefined;
			state.queryParams.paperType = undefined;
			state.queryParams.status = undefined;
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
			state.dialogTitle = '添加科研论文';
			state.ruleForm = defaultForm();
			state.dialogVisible = true;
			nextTick(() => (unref(ruleFormRef) as any)?.clearValidate());
		};

		const openEditDialog = (row: any) => {
			state.dialogTitle = '修改科研论文';
			state.ruleForm = {
				...defaultForm(),
				...row,
				publishDate: normalizeDate(row.publishDate),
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
				const request = state.ruleForm.id ? updateResearchPaper(state.ruleForm) : addResearchPaper(state.ruleForm);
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
				ElMessage.warning('请选择要删除的科研论文');
				return;
			}
			const msg = row?.id ? `是否确认删除论文"${row.paperTitle || row.id}"?` : `是否确认删除选中的${ids.length}篇论文?`;
			ElMessageBox({
				message: msg,
				title: '警告',
				showCancelButton: true,
				confirmButtonText: '确定',
				cancelButtonText: '取消',
				type: 'warning',
			}).then(() => {
				deleteResearchPaper(ids).then(() => {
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
			if (status === '录用') return 'warning';
			if (status === '撰写中') return 'info';
			return status ? 'success' : 'danger';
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
