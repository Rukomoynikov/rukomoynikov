<script lang="ts">
	import { experience } from '$lib/experience';

	const linkedin = 'https://uk.linkedin.com/in/max-rukomoynikov-2a4b0510';
	const skills = [
		['Languages', 'Ruby, TypeScript, JavaScript, Elixir, Rust'],
		['Web development', 'Ruby on Rails, Phoenix, React, Vue'],
		['Testing', 'RSpec, Capybara, Playwright, Vitest'],
		['Infrastructure', 'AWS, Docker, Kubernetes, GitHub Actions, GitLab CI']
	];
	const projects = [
		{
			name: 'GitBiased',
			description:
				'A GitHub dashboard for following pull requests, build health and team activity across repositories.',
			screenshot: '/projects/gitbiased.png',
			alt: 'GitBiased dashboard showing pull request trends, CI checks and repository health.',
			links: [
				{ label: 'Web app', href: 'https://gitbiased.com/' },
				{ label: 'App Store', href: 'https://apps.apple.com/app/gitbiased/id6782933062' }
			]
		},
		{
			name: 'Chesspoly',
			description:
				'A chess variant where each player starts with a king and three coins. Earn coins and buy pieces as the game unfolds.',
			screenshot: '/projects/chesspoly.png',
			alt: 'A Chesspoly match between two bots, showing the board and each player’s remaining coins.',
			links: [
				{ label: 'Play on the web', href: 'https://chesspoly.com/' },
				{ label: 'App Store', href: 'https://apps.apple.com/app/chesspolly/id6798789898' }
			]
		},
		{
			name: 'Worko',
			description:
				'A hiring workspace where teams publish roles, review applications and move candidates through interview stages. Candidates can apply from their phones.',
			screenshot: '/projects/worko.png',
			alt: 'Worko’s hiring pipeline with stage counts, a candidate list and answers to application questions.',
			links: [{ label: 'Desktop & mobile web', href: 'https://worko.work/' }]
		}
	];
</script>

<div class="portfolio-page">
	<div class="site-width">
		<section class="intro" aria-labelledby="intro-title">
			<div class="availability"><span></span>Open to work</div>
			<h1 id="intro-title">Full-stack<br /><em>engineer.</em></h1>
			<p class="bio">
				I'm Max Rukomoynikov, a software engineer based in London. I build web applications with
				Ruby and TypeScript, and tools that make developers’ lives easier.
			</p>
			<div class="actions">
				<a class="contact" href="mailto:rukomoynikov@gmail.com"
					>Get in touch <span aria-hidden="true">↗</span></a
				>
				<a class="text-link" href="/Max_Rukomoynikov_Full_Stack_Ruby_React_CV.pdf" download
					>Download CV (PDF)</a
				>
				<a class="text-link" href={linkedin}>LinkedIn <span aria-hidden="true">↗</span></a>
				<a class="text-link" href="#projects">View projects <span aria-hidden="true">↓</span></a>
			</div>
		</section>

		<section class="spread" aria-labelledby="skills">
			<h2 id="skills" class="section-title">Skills</h2>
			<dl class="skills">
				{#each skills as [category, tools]}
					<div>
						<dt>{category}</dt>
						<dd>{tools}</dd>
					</div>
				{/each}
			</dl>
		</section>

		<section class="spread" aria-labelledby="experience">
			<div class="section-heading">
				<h2 id="experience" class="section-title">Experience</h2>
				<a class="text-link" href={linkedin}>View LinkedIn profile ↗</a>
			</div>
			<div class="entries">
				{#each experience as job}
					<article>
						<h3>{job.company}</h3>
						<span class="context">{job.dates}</span>
						<p class="job-role">{job.role}</p>
						<ul class="job-work">
							{#each job.highlights as highlight}
								<li>{highlight}</li>
							{/each}
						</ul>
						{#if job.tools}
							<p class="job-tools"><strong>Tools &amp; techniques</strong> {job.tools}</p>
						{/if}
					</article>
				{/each}
			</div>
		</section>

		<section class="project-section" aria-labelledby="projects">
			<div class="project-heading">
				<h2 id="projects" class="section-title">Personal projects</h2>
				<a class="text-link" href="https://github.com/Rukomoynikov">GitHub profile ↗</a>
			</div>
			<div class="project-grid">
				{#each projects as project}
					<article>
						<a
							class="project-image"
							href={project.screenshot}
							aria-label={'View full-size ' + project.name + ' screenshot'}
						>
							<img src={project.screenshot} alt={project.alt} loading="lazy" />
						</a>
						<h3>{project.name}</h3>
						<p>{project.description}</p>
						<div class="project-links">
							{#each project.links as link}
								<a class="text-link" href={link.href} aria-label={project.name + ' — ' + link.label}
									>{link.label} <span aria-hidden="true">↗</span></a
								>
							{/each}
						</div>
					</article>
				{/each}
			</div>
		</section>
	</div>
</div>

<style>
	.intro {
		padding: clamp(52px, 7vw, 94px) 0;
	}
	.availability {
		display: flex;
		align-items: center;
		gap: 9px;
		font: 600 0.75rem var(--mono);
		color: #37624a;
		text-transform: uppercase;
		letter-spacing: 0.09em;
	}
	.availability span {
		width: 8px;
		height: 8px;
		background: #44855b;
		border-radius: 50%;
	}
	h1 {
		font:
			normal clamp(4.5rem, 8vw, 7.3rem)/0.94 Georgia,
			serif;
		letter-spacing: -0.075em;
	}
	.intro h1 {
		margin: 26px 0 22px;
	}
	h1 em {
		color: var(--accent);
		font-weight: 400;
	}
	.bio {
		max-width: 480px;
		font-size: 1.15rem;
		line-height: 1.55;
		color: var(--muted);
	}
	.actions {
		display: flex;
		flex-wrap: wrap;
		gap: 24px;
		align-items: center;
		margin-top: 28px;
	}
	.contact {
		background: var(--ink);
		color: #fff;
		padding: 12px 17px;
		border-radius: 4px;
		text-decoration: none;
		font-weight: 600;
	}
	.contact span {
		margin-left: 12px;
	}
	.contact:hover {
		background: var(--accent);
	}
	.spread {
		display: grid;
		grid-template-columns: minmax(210px, 1fr) minmax(0, 2fr);
		gap: 36px;
		padding: clamp(36px, 5vw, 60px) 0;
		border-top: 1px solid var(--rule);
	}
	.section-heading .text-link {
		display: inline-block;
		margin-top: 16px;
	}
	.skills {
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 24px 32px;
		margin: 0;
	}
	dt,
	.context {
		font: 0.75rem/1.5 var(--mono);
		color: var(--accent);
	}
	dt {
		margin-bottom: 6px;
	}
	dd {
		margin: 0;
		line-height: 1.55;
	}
	.entries article {
		display: grid;
		grid-template-columns: 1fr auto;
		gap: 6px 18px;
	}
	.entries article + article {
		border-top: 1px solid var(--rule);
		padding-top: 22px;
		margin-top: 22px;
	}
	h3 {
		font-size: 1.33rem;
		font-weight: 600;
		letter-spacing: -0.035em;
	}
	.project-section {
		border-top: 1px solid var(--rule);
		padding-block: clamp(36px, 5vw, 60px);
	}
	.project-heading,
	.project-links {
		display: flex;
		align-items: baseline;
		flex-wrap: wrap;
		gap: 12px 20px;
	}
	.project-heading {
		justify-content: space-between;
		margin-bottom: 28px;
	}
	.project-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(min(100%, 270px), 1fr));
		gap: 32px 24px;
	}
	.project-grid article {
		display: flex;
		flex-direction: column;
	}
	.project-image {
		display: grid;
		place-items: center;
		margin-bottom: 16px;
		padding: 12px;
		aspect-ratio: 1.48;
		background: #edece5;
		border: 1px solid var(--rule);
	}
	.project-image:hover {
		border-color: var(--accent);
	}
	.project-image img {
		width: 100%;
		height: 100%;
		min-height: 0;
		object-fit: contain;
	}
	.project-grid p {
		margin: 6px 0 14px;
		line-height: 1.55;
		color: var(--muted);
	}
	.project-links {
		margin-top: auto;
	}
	.context {
		align-self: center;
		text-align: right;
	}
	.entries p {
		grid-column: 1 / -1;
		color: var(--muted);
		line-height: 1.55;
		max-width: 64ch;
	}
	.entries .job-role {
		color: var(--ink);
		font-weight: 600;
	}
	.job-work {
		grid-column: 1 / -1;
		margin: 8px 0 4px;
		padding-left: 1.15rem;
		line-height: 1.55;
		max-width: 66ch;
	}
	.job-work li + li {
		margin-top: 6px;
	}
	.job-work li::marker {
		color: var(--accent);
	}
	.job-tools {
		font-size: 0.92rem;
	}
	.job-tools strong {
		color: var(--ink);
		margin-right: 0.4em;
	}
	@media (max-width: 760px) {
		.spread {
			grid-template-columns: 1fr;
			gap: 24px;
		}
	}
	@media (max-width: 480px) {
		.skills {
			grid-template-columns: 1fr;
			gap: 18px;
		}
		.entries article {
			grid-template-columns: 1fr;
		}
		.context {
			text-align: left;
		}
		.section-heading .text-link {
			margin-top: 10px;
		}
	}
</style>
