import { compute_codes } from '$lib/code_highlighter';
import type { LayoutServerLoad } from './$types';

export const load: LayoutServerLoad = async ({ route }) => {
	const isArticle = /^\/(posts|today-i-learned)\//.test(route.id ?? '');
	return { codes: isArticle ? await compute_codes() : undefined };
};
