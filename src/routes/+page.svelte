<script lang="ts">
	import CareerTimeline from '$components/CareerTimeline.svelte';
	import ContactSection from '$components/ContactSection.svelte';
	import { careerStartYear, experience, formatDates } from '$lib/experience';

	const linkedin = 'https://uk.linkedin.com/in/max-rukomoynikov-2a4b0510';
	const facts = [
		['Based in', 'London, UK'],
		['Currently', 'Software Developer, 360insights'],
		['Experience', `${careerStartYear} — present`]
	];
	const skills = [
		['Languages', ['Ruby', 'TypeScript', 'JavaScript', 'Elixir', 'Rust']],
		['Web development', ['Ruby on Rails', 'Phoenix', 'React', 'Vue']],
		['Testing', ['RSpec', 'Capybara', 'Playwright', 'Vitest']],
		['Infrastructure', ['AWS', 'Docker', 'Kubernetes', 'GitHub Actions', 'GitLab CI']]
	] as const;
	const projects = [
		{
			name: 'GitBiased',
			platforms: 'Web · iOS',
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
			platforms: 'Web · iOS',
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
			platforms: 'Desktop · Mobile web',
			description:
				'A hiring workspace where teams publish roles, review applications and move candidates through interview stages. Candidates can apply from their phones.',
			screenshot: '/projects/worko.png',
			alt: 'Worko’s hiring pipeline with stage counts, a candidate list and answers to application questions.',
			links: [{ label: 'Open Worko', href: 'https://worko.work/' }]
		}
	];
</script>

<div class="redesign">
	<section class="hero grid-backdrop" aria-labelledby="intro-title">
		<div class="wrap hero-inner">
			<div class="hero-main">
				<p class="eyebrow">Ruby · TypeScript · Elixir</p>
				<h1 id="intro-title">Full-stack<br />engineer<span class="dot">.</span></h1>
				<p class="lede">
					I’m Max Rukomoynikov, a software engineer based in London. I build web applications with
					Ruby and TypeScript, and tools that make developers’ lives easier.
				</p>
				<div class="actions">
					<a class="button button--accent" href="mailto:rukomoynikov@gmail.com"
						>Get in touch <span aria-hidden="true">↗</span></a
					>
					<a class="button" href={linkedin}>LinkedIn <span aria-hidden="true">↗</span></a>
					<a class="button" href="/Max_Rukomoynikov_Full_Stack_Ruby_React_CV.pdf" download
						>Download CV (PDF) <span aria-hidden="true">↓</span></a
					>
					<a class="button button--plain" href="#projects"
						>View projects <span aria-hidden="true">↓</span></a
					>
				</div>
			</div>
			<dl class="facts">
				{#each facts as [term, detail]}
					<div>
						<dt>{term}</dt>
						<dd>{detail}</dd>
					</div>
				{/each}
			</dl>
		</div>
	</section>

	<section id="experience" class="section" aria-labelledby="experience-title">
		<div class="wrap section-inner">
			<div class="section-head">
				<div class="heading">
					<span class="section-index">(01)</span>
					<h2 id="experience-title" class="section-title">Experience</h2>
				</div>
				<a class="underline-link" href={linkedin}
					>View LinkedIn profile <span aria-hidden="true">↗</span></a
				>
			</div>

			<CareerTimeline />

			<div class="jobs">
				{#each experience as job, i}
					<article class:current={i === 0}>
						<p class="dates">{formatDates(job)}</p>
						<div class="job-title">
							<h3>{job.company}</h3>
							<p>{job.role}</p>
						</div>
						<div class="job-details">
							<ul>
								{#each job.highlights as highlight}
									<li>{highlight}</li>
								{/each}
							</ul>
							{#if job.tools}
								<p class="stack"><span>Stack</span>{job.tools.join(' · ')}</p>
							{/if}
						</div>
					</article>
				{/each}
			</div>
		</div>
	</section>

	<section id="projects" class="section" aria-labelledby="projects-title">
		<div class="wrap section-inner">
			<div class="section-head">
				<div class="heading">
					<span class="section-index">(02)</span>
					<h2 id="projects-title" class="section-title">Personal projects</h2>
				</div>
				<a class="underline-link" href="https://github.com/Rukomoynikov"
					>GitHub profile <span aria-hidden="true">↗</span></a
				>
			</div>
			<div class="projects">
				{#each projects as project}
					<article>
						<a
							class="screenshot"
							href={project.screenshot}
							aria-label={'View full-size ' + project.name + ' screenshot'}
						>
							<img src={project.screenshot} alt={project.alt} loading="lazy" />
						</a>
						<div class="project-body">
							<div class="project-title">
								<h3>{project.name}</h3>
								<span>{project.platforms}</span>
							</div>
							<p>{project.description}</p>
							<div class="project-links">
								{#each project.links as link}
									<a href={link.href} aria-label={project.name + ' — ' + link.label}
										>{link.label} <span aria-hidden="true">↗</span></a
									>
								{/each}
							</div>
						</div>
					</article>
				{/each}
			</div>
		</div>
	</section>

	<section id="skills" class="section" aria-labelledby="skills-title">
		<div class="wrap skills-inner">
			<div class="heading">
				<span class="section-index">(03)</span>
				<h2 id="skills-title" class="section-title">Skills</h2>
			</div>
			<div class="skills">
				{#each skills as [category, tools]}
					<div>
						<h3>{category}</h3>
						<ul>
							{#each tools as tool}
								<li>{tool}</li>
							{/each}
						</ul>
					</div>
				{/each}
			</div>
		</div>
	</section>

	<ContactSection label="(04) Contact" link={{ label: 'Blog', href: '/blog/' }} />
</div>

<style>
	/* Hero */
	.hero {
		border-bottom: 1px solid var(--rule);
	}
	.hero-inner {
		display: flex;
		flex-wrap: wrap;
		align-items: flex-end;
		gap: 56px 64px;
		padding-top: clamp(64px, 9vw, 128px);
		padding-bottom: clamp(56px, 7vw, 104px);
	}
	.hero-main {
		flex: 999 1 620px;
		min-width: 0;
		display: flex;
		flex-direction: column;
		gap: 32px;
	}
	h1 {
		font-family: var(--display);
		font-weight: 600;
		font-size: clamp(56px, 10.5vw, 152px);
		line-height: 0.9;
		letter-spacing: -0.045em;
	}
	.dot {
		color: var(--accent);
	}
	.lede {
		max-width: 560px;
		font-size: 20px;
		line-height: 1.55;
		color: var(--ink-soft);
		text-wrap: pretty;
	}
	.actions {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 12px;
	}
	.button {
		display: inline-flex;
		align-items: center;
		gap: 10px;
		min-height: 52px;
		padding: 0 22px;
		border: 1px solid var(--rule-strong);
		border-radius: 2px;
		background: var(--surface);
		font-weight: 500;
		font-size: 16px;
		text-decoration: none;
	}
	.button--accent {
		border-color: var(--accent);
		background: var(--accent);
		font-weight: 600;
	}
	.button--plain {
		gap: 8px;
		padding: 0 12px;
		border-color: transparent;
		background: none;
		color: var(--ink-soft);
	}
	.facts {
		flex: 1 1 360px;
		max-width: 420px;
		display: flex;
		flex-direction: column;
		border-top: 1px solid var(--rule-strong);
	}
	.facts div {
		display: flex;
		justify-content: space-between;
		align-items: baseline;
		gap: 24px;
		padding: 14px 0;
		border-bottom: 1px solid var(--rule);
	}
	.facts dt {
		font-family: var(--mono);
		font-size: 12px;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		color: var(--muted);
	}
	.facts dd {
		font-size: 15px;
		text-align: right;
	}

	/* Shared section scaffolding */
	.section {
		border-bottom: 1px solid var(--rule);
	}
	.section-inner {
		display: flex;
		flex-direction: column;
		gap: 48px;
		padding-block: clamp(64px, 8vw, 112px);
	}
	.section-head {
		display: flex;
		flex-wrap: wrap;
		align-items: flex-end;
		justify-content: space-between;
		gap: 16px 32px;
	}
	.heading {
		display: flex;
		flex-direction: column;
		gap: 14px;
	}

	/* Experience */
	.jobs {
		display: flex;
		flex-direction: column;
		border-top: 1px solid var(--rule);
	}
	.jobs article {
		display: flex;
		flex-wrap: wrap;
		gap: 12px 40px;
		padding: 32px 0;
		border-bottom: 1px solid var(--rule);
	}
	.dates {
		flex: 0 1 180px;
		padding-top: 6px;
		font-family: var(--mono);
		font-size: 13px;
		letter-spacing: 0.02em;
		color: var(--muted);
	}
	.current .dates {
		font-weight: 500;
		color: var(--ink);
	}
	.job-title {
		flex: 1 1 260px;
		display: flex;
		flex-direction: column;
		gap: 6px;
	}
	.job-title h3 {
		font-family: var(--display);
		font-weight: 600;
		font-size: 24px;
		line-height: 1.2;
		letter-spacing: -0.02em;
	}
	.job-title p {
		font-size: 15px;
		line-height: 1.5;
		color: var(--muted);
	}
	.job-details {
		flex: 999 1 460px;
		min-width: 0;
		display: flex;
		flex-direction: column;
		gap: 16px;
	}
	.job-details ul {
		padding: 0;
		list-style: none;
		display: flex;
		flex-direction: column;
		gap: 10px;
		color: var(--ink-soft);
		text-wrap: pretty;
	}
	.job-details li {
		display: flex;
		gap: 14px;
	}
	.job-details li::before {
		content: '';
		flex: none;
		width: 10px;
		height: 2px;
		margin-top: 12px;
		background: var(--accent);
	}
	.stack {
		font-family: var(--mono);
		font-size: 12px;
		line-height: 1.7;
		color: var(--muted);
	}
	.stack span {
		margin-right: 12px;
		color: var(--ink);
	}

	/* Projects */
	.projects {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(min(340px, 100%), 1fr));
		gap: 24px;
	}
	.projects article {
		display: flex;
		flex-direction: column;
		background: var(--surface);
		border: 1px solid var(--rule);
		border-radius: 4px;
		overflow: hidden;
	}
	.screenshot {
		display: grid;
		place-items: center;
		aspect-ratio: 4 / 3;
		padding: 20px;
		background: var(--surface-muted);
		border-bottom: 1px solid var(--rule);
	}
	.screenshot img {
		width: 100%;
		height: 100%;
		min-height: 0;
		object-fit: contain;
	}
	.project-body {
		flex: 1;
		display: flex;
		flex-direction: column;
		gap: 12px;
		padding: 28px;
	}
	.project-title {
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		justify-content: space-between;
		gap: 8px 16px;
	}
	.project-title h3 {
		font-family: var(--display);
		font-weight: 600;
		font-size: 30px;
		line-height: 1.15;
		letter-spacing: -0.025em;
	}
	.project-title span {
		font-family: var(--mono);
		font-size: 12px;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: var(--muted);
	}
	.project-body p {
		color: var(--ink-soft);
		text-wrap: pretty;
	}
	.project-links {
		margin-top: auto;
		padding-top: 12px;
		display: flex;
		flex-wrap: wrap;
		gap: 4px 24px;
	}
	.project-links a {
		display: inline-flex;
		align-items: center;
		gap: 6px;
		min-height: 44px;
		font-weight: 500;
		font-size: 15px;
		text-decoration-color: var(--accent);
		text-decoration-thickness: 2px;
		text-underline-offset: 5px;
	}

	/* Skills */
	.skills-inner {
		display: flex;
		flex-wrap: wrap;
		gap: 40px 64px;
		padding-block: clamp(64px, 8vw, 112px);
	}
	.skills-inner .heading {
		flex: 1 1 280px;
	}
	.skills {
		flex: 999 1 640px;
		min-width: 0;
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(min(190px, 100%), 1fr));
		gap: 32px;
	}
	.skills > div {
		display: flex;
		flex-direction: column;
		gap: 16px;
		padding-top: 18px;
		border-top: 1px solid var(--rule-strong);
	}
	.skills h3 {
		font-family: var(--mono);
		font-weight: 400;
		font-size: 12px;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		color: var(--muted);
	}
	.skills ul {
		padding: 0;
		list-style: none;
		display: flex;
		flex-direction: column;
		gap: 4px;
		font-family: var(--display);
		font-weight: 500;
		font-size: 24px;
		line-height: 1.35;
		letter-spacing: -0.02em;
	}
</style>
