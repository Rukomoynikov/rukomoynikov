<script lang="ts">
	import ContactSection from '$components/ContactSection.svelte';

	const sections = [
		{
			label: 'Articles',
			unit: 'posts',
			links: [
				{ title: 'Rails on Docker', href: '/posts/rails-on-docker/', tags: 'Rails · Docker' },
				{
					title: 'How to make a Telegram bot in Elixir',
					href: '/posts/elixir-telegram-bot/',
					tags: 'Elixir'
				},
				{
					title: 'Deploy an Elixir LiveView app to Amazon Lightsail',
					href: '/posts/deploy-elixir-app-on-lightsail/',
					tags: 'Elixir · AWS'
				},
				{
					title: 'Three solutions to the LeetCode “Same Tree” challenge',
					href: '/posts/three-versions-of-leetcode-same-tree/',
					tags: 'Algorithms'
				},
				{
					title: 'Implement max and min heaps in TypeScript',
					href: '/posts/heap-it/',
					tags: 'TypeScript'
				},
				{
					title: 'I bought a Genki ShadowCast 2 Pro',
					href: '/posts/i-bought-genki-shadowcast-2-pro/',
					tags: 'Gear'
				}
			]
		},
		{
			label: 'Today I learned',
			unit: 'notes',
			links: [
				{
					title: 'Set up Traefik endpoints',
					href: '/today-i-learned/traefik-label-for-router/',
					tags: 'Traefik'
				},
				{
					title: 'Trigger Phoenix controllers from Mix tasks',
					href: '/today-i-learned/how_to_test_phoenix_controllers/',
					tags: 'Phoenix'
				}
			]
		}
	];
	const total = sections.reduce((count, section) => count + section.links.length, 0);
	const pad = (n: number) => String(n).padStart(2, '0');
</script>

<div class="redesign">
	<section class="hero grid-backdrop" aria-labelledby="blog-title">
		<div class="wrap hero-inner">
			<p class="eyebrow">Articles and notes — {total} posts</p>
			<h1 id="blog-title">Blog<span class="dot">.</span></h1>
		</div>
	</section>

	<section class="listing">
		<div class="wrap listing-inner">
			{#each sections as section, i}
				<div class="group">
					<div class="group-head">
						<span class="section-index">({pad(i + 1)})</span>
						<h2 id="section-{i + 1}">{section.label}</h2>
						<span class="count">{section.links.length} {section.unit}</span>
					</div>
					<ul aria-labelledby="section-{i + 1}">
						{#each section.links as link, n}
							<li>
								<a href={link.href}>
									<span class="title"
										><span class="number">{pad(n + 1)}</span><span class="name">{link.title}</span
										></span
									>
									<span class="meta"
										><span class="tags">{link.tags}</span><span class="arrow" aria-hidden="true"
											>→</span
										></span
									>
								</a>
							</li>
						{/each}
					</ul>
				</div>
			{/each}
		</div>
	</section>

	<ContactSection label="Contact" link={{ label: 'Portfolio', href: '/' }} />
</div>

<style>
	.hero {
		border-bottom: 1px solid var(--rule);
	}
	.hero-inner {
		display: flex;
		flex-direction: column;
		gap: 32px;
		padding-top: clamp(64px, 9vw, 128px);
		padding-bottom: clamp(48px, 6vw, 88px);
	}
	h1 {
		font-family: var(--display);
		font-weight: 600;
		font-size: clamp(64px, 12vw, 176px);
		line-height: 0.9;
		letter-spacing: -0.05em;
	}
	.dot {
		color: var(--accent);
	}
	.listing {
		border-bottom: 1px solid var(--rule);
	}
	.listing-inner {
		display: flex;
		flex-direction: column;
		gap: 88px;
		padding-block: clamp(64px, 8vw, 112px);
	}
	.group {
		display: flex;
		flex-wrap: wrap;
		gap: 32px 64px;
	}
	.group-head {
		flex: 1 1 280px;
		display: flex;
		flex-direction: column;
		gap: 14px;
	}
	h2 {
		font-family: var(--display);
		font-weight: 600;
		font-size: clamp(32px, 4vw, 56px);
		line-height: 1;
		letter-spacing: -0.035em;
	}
	.count {
		font-family: var(--mono);
		font-size: 13px;
		color: var(--muted);
	}
	ul {
		flex: 999 1 640px;
		min-width: 0;
		padding: 0;
		list-style: none;
		display: flex;
		flex-direction: column;
		border-top: 1px solid var(--rule-strong);
	}
	li {
		border-bottom: 1px solid var(--rule);
	}
	li a {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 8px 24px;
		padding: 26px 0;
		text-decoration: none;
	}
	.title {
		flex: 1 1 320px;
		min-width: 0;
		display: flex;
		align-items: baseline;
		gap: 24px;
	}
	.number {
		flex: none;
		width: 28px;
		font-family: var(--mono);
		font-size: 13px;
		color: var(--muted);
	}
	.name {
		font-family: var(--display);
		font-weight: 500;
		font-size: clamp(20px, 2vw, 28px);
		line-height: 1.25;
		letter-spacing: -0.02em;
		text-wrap: pretty;
	}
	.meta {
		flex: none;
		margin-left: auto;
		display: flex;
		align-items: center;
		gap: 20px;
	}
	.tags {
		font-family: var(--mono);
		font-size: 12px;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: var(--muted);
	}
	.arrow {
		font-size: 20px;
		color: var(--accent);
	}
</style>
