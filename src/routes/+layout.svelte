<script lang="ts">
	import '@fontsource/ibm-plex-sans';
	import '$assets/stylesheet/global.css';

	import '@fontsource/ibm-plex-sans/latin-600.css';
	import { page } from '$app/state';
	import DefaultSocialIcon from '$assets/images/facebook_share/facebook_cover_1200x630.jpg';

	let { children } = $props();
	const title = $derived(page.data.title ?? 'Max Rukomoynikov');
	const description = $derived(
		page.data.description ?? 'Software engineering projects and writing by Max Rukomoynikov.'
	);
	const image = $derived(`https://rukomoynikov.com${page.data.image ?? DefaultSocialIcon}`);
	const blog = $derived(/^\/(blog|posts|today-i-learned)(\/|$)/.test(page.route.id ?? ''));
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
	<div class="site-width masthead-inner">
		<a href="/" class="identity"
			><span class="monogram" aria-hidden="true">mr<span>.</span></span>Max Rukomoynikov</a
		>
		<nav aria-label="Main navigation">
			<a href="/" aria-current={page.route.id === '/' ? 'page' : undefined}>Portfolio</a>
			<a
				href="/blog/"
				aria-current={blog ? (page.route.id === '/blog' ? 'page' : 'location') : undefined}>Blog</a
			>
		</nav>
	</div>
</header>
<main>{@render children()}</main>

<style>
	.masthead {
		background: var(--paper);
		color: var(--ink);
		border-bottom: 1px solid var(--rule);
	}
	.masthead-inner,
	.identity,
	nav {
		display: flex;
		align-items: center;
	}
	.masthead-inner {
		justify-content: space-between;
		min-height: 76px;
		gap: 16px;
	}
	.masthead a {
		color: inherit;
		text-decoration: none;
	}
	.identity {
		gap: 12px;
		font-weight: 600;
		letter-spacing: -0.035em;
		font-size: 1.16rem;
	}
	.monogram {
		display: inline-block;
		background: var(--ink);
		color: white;
		padding: 4px 7px 7px;
		font:
			bold 21px/1.05 Georgia,
			serif;
		letter-spacing: -2px;
	}
	.monogram span {
		color: #f5a073;
	}
	nav {
		gap: 28px;
		align-self: stretch;
	}
	nav a {
		display: grid;
		align-items: center;
		font-size: 0.94rem;
		position: relative;
	}
	nav a[aria-current]::after {
		content: '';
		position: absolute;
		bottom: 17px;
		width: 100%;
		height: 2px;
		background: var(--accent);
	}
	nav a:hover,
	.identity:hover {
		color: var(--accent);
	}
	@media (max-width: 460px) {
		.masthead-inner {
			min-height: 65px;
		}
		nav {
			gap: 16px;
		}
		.identity {
			font-size: 1rem;
			gap: 8px;
		}
		nav a[aria-current]::after {
			bottom: 12px;
		}
	}
</style>
