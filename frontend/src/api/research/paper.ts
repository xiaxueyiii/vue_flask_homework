import request from '/@/utils/request';

export function listResearchPaper(query: any) {
	return request({
		url: '/ResearchPaper/list',
		method: 'get',
		params: query,
	});
}

export function getResearchPaper(id: number) {
	return request({
		url: '/ResearchPaper/detail?Id=' + id,
		method: 'get',
	});
}

export function addResearchPaper(data: any) {
	return request({
		url: '/ResearchPaper/add',
		method: 'post',
		data,
	});
}

export function updateResearchPaper(data: any) {
	return request({
		url: '/ResearchPaper/update',
		method: 'post',
		data,
	});
}

export function deleteResearchPaper(ids: Array<number>) {
	return request({
		url: '/ResearchPaper/delete',
		method: 'post',
		data: ids,
	});
}
