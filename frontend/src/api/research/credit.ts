import request from '/@/utils/request';

export function listResearchCredit(query: any) {
	return request({
		url: '/ResearchCredit/list',
		method: 'get',
		params: query,
	});
}

export function getResearchCredit(id: number) {
	return request({
		url: '/ResearchCredit/detail?Id=' + id,
		method: 'get',
	});
}

export function addResearchCredit(data: any) {
	return request({
		url: '/ResearchCredit/add',
		method: 'post',
		data,
	});
}

export function updateResearchCredit(data: any) {
	return request({
		url: '/ResearchCredit/update',
		method: 'post',
		data,
	});
}

export function deleteResearchCredit(ids: Array<number>) {
	return request({
		url: '/ResearchCredit/delete',
		method: 'post',
		data: ids,
	});
}
