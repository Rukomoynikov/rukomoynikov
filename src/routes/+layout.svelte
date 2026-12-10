<script lang="ts">
	import '@fontsource/inter/400.css';
	import '@fontsource/inter/500.css';
	import '@fontsource/inter/600.css';
	import '@fontsource/inter-tight/500.css';
	import '@fontsource/inter-tight/600.css';
	import '@fontsource/jetbrains-mono/400.css';
	import '@fontsource/jetbrains-mono/500.css';
	import '$assets/stylesheet/global.css';
	import { page } from '$app/state';
	import DefaultSocialIcon from '$assets/images/facebook_share/facebook_cover_1200x630.jpg';

	let { children } = $props();
	const title = $derived(page.data.title ?? 'Max Rukomoynikov');
	const description = $derived(
		page.data.description ?? 'Software engineering projects and writing by Max Rukomoynikov.'
	);
	const image = $derived(`https://rukomoynikov.com${page.data.image ?? DefaultSocialIcon}`);
	const blog = $derived(/^\/(blog|posts|today-i-learned)(\/|$)/.test(page.route.id ?? ''));
	const year = new Date().getFullYear();
</script>

<svelte:head>
	<title>{title}</title>
	<meta name="description" content={description} />
	<link rel="canonical" href={page.url.pathname} />
	<meta name="keywords" content="rails, ruby, typescript, react, elixir, rust" />
	<meta name="robots" content="index,follow" />
	<meta name="googlebot" content="index,follow" />
	<meta name="twitter:card" content="summary_large_image" />
	<meta name="twitter:site" content="@MRukomoynikov" />
	<meta name="twitter:description" content={description} />
	<meta name="twitter:image" content={image} />
	<meta property="og:title" content={title} />
	<meta property="og:description" content={description} />
	<meta property="og:image:url" content={image} />
	<meta property="og:image:width" content="1200" />
	<meta property="og:image:height" content="630" />
	<meta property="og:image:alt" content={title} />
	<meta property="og:url" content={page.url.pathname} />
	<meta property="og:type" content="website" />
	<meta property="og:site_name" content={title} />
</svelte:head>

<header class="masthead">
	<div class="wrap masthead-inner">
		<a href="/" class="identity"
			><span class="monogram" aria-hidden="true">mr.</span><span>Max Rukomoynikov</span></a
		>
		<nav aria-label="Main navigation">
			<a href="/" aria-current={page.route.id === '/' ? 'page' : undefined}>Portfolio</a>
			<a
				href="/blog/"
				aria-current={blog ? (page.route.id === '/blog' ? 'page' : 'location') : undefined}>Blog</a
			>
			<span class="status"><span aria-hidden="true"></span>Open to work</span>
		</nav>
	</div>
</header>
<main>{@render children()}</main>
<footer class="site-footer">
	<div class="wrap footer-inner">
		<span>© {year} Max Rukomoynikov</span>
		<span>London, UK</span>
	</div>
</footer>

<style>
	.masthead {
		border-bottom: 1px solid var(--rule);
	}
	.masthead-inner {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: space-between;
		gap: 12px 32px;
		padding-block: 18px;
	}
	.identity {
		display: flex;
		align-items: center;
		gap: 12px;
		min-height: 44px;
		text-decoration: none;
		font-weight: 600;
		font-size: 15px;
		letter-spacing: -0.01em;
	}
	.monogram {
		display: grid;
		place-items: center;
		width: 40px;
		height: 40px;
		background: var(--accent);
		color: var(--ink);
		font-family: var(--display);
		font-weight: 600;
		font-size: 17px;
		letter-spacing: -0.03em;
		border-radius: 2px;
	}
	nav {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 8px 28px;
		font-size: 15px;
	}
	nav a {
		display: inline-flex;
		align-items: center;
		min-height: 44px;
		color: var(--muted);
		text-decoration: none;
		border-bottom: 2px solid transparent;
	}
	nav a[aria-current] {
		color: var(--ink);
		border-bottom-color: var(--accent);
	}
	.status {
		display: inline-flex;
		align-items: center;
		gap: 8px;
		padding: 7px 12px;
		border: 1px solid #b6dcc4;
		border-radius: 999px;
		font-family: var(--mono);
		font-size: 12px;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: #1e7a45;
	}
	.status span {
		width: 7px;
		height: 7px;
		border-radius: 50%;
		background: #23a055;
		box-shadow: 0 0 0 3px #d7eedf;
	}
	.footer-inner {
		display: flex;
		flex-wrap: wrap;
		justify-content: space-between;
		gap: 8px 24px;
		padding-block: 24px;
		font-family: var(--mono);
		font-size: 12px;
		letter-spacing: 0.04em;
		color: var(--muted);
	}
</style>
