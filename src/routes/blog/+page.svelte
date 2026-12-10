<script lang="ts">
	const sections = [
		{
			label: 'Articles',
			links: [
				['Rails on Docker', '/posts/rails-on-docker/'],
				['How to make a Telegram bot in Elixir', '/posts/elixir-telegram-bot/'],
				[
					'Deploy an Elixir LiveView app to Amazon Lightsail',
					'/posts/deploy-elixir-app-on-lightsail/'
				],
				[
					'Three solutions to the LeetCode “Same Tree” challenge',
					'/posts/three-versions-of-leetcode-same-tree/'
				],
				['Implement max and min heaps in TypeScript', '/posts/heap-it/'],
				['I bought a Genki ShadowCast 2 Pro', '/posts/i-bought-genki-shadowcast-2-pro/']
			]
		},
		{
			label: 'Today I learned',
			links: [
				['Set up Traefik endpoints', '/today-i-learned/traefik-label-for-router/'],
				[
					'Trigger Phoenix controllers from Mix tasks',
					'/today-i-learned/how_to_test_phoenix_controllers/'
				]
			]
		}
	];
</script>

<div class="portfolio-page">
	<div class="site-width">
		<h1>Blog</h1>
		{#each sections as section}
			<section>
				<h2 class="section-title">{section.label}</h2>
				<ul>
					{#each section.links as [title, href]}<li>
							<a {href}>{title}<span aria-hidden="true">→</span></a>
						</li>{/each}
				</ul>
			</section>
		{/each}
	</div>
</div>

<style>
	.portfolio-page h1 {
		padding: clamp(50px, 8vw, 100px) 0;
		font:
			normal clamp(4.5rem, 9vw, 7rem)/1 Georgia,
			serif;
		letter-spacing: -0.075em;
	}
	section {
		display: grid;
		grid-template-columns: 1fr 2fr;
		gap: 36px;
		padding: clamp(30px, 5vw, 60px) 0;
		border-top: 1px solid var(--rule);
	}
	ul {
		padding: 0;
		margin: 0;
		list-style: none;
	}
	li + li {
		border-top: 1px solid var(--rule);
	}
	li a {
		display: flex;
		align-items: baseline;
		justify-content: space-between;
		gap: 18px;
		padding: 15px 0;
		color: var(--ink);
		text-decoration: none;
		font-size: 1.22rem;
	}
	li:first-child a {
		padding-top: 4px;
	}
	li a:hover {
		color: var(--accent);
		text-decoration: underline;
	}
	li span {
		color: var(--accent);
	}
	@media (max-width: 760px) {
		section {
			grid-template-columns: 1fr;
			gap: 20px;
		}
	}
</style>
