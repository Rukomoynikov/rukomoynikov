<script lang="ts">
	import { careerStartYear, experience, formatPeriod } from '$lib/experience';

	// The chart runs from the first year of the career to the end of the current year.
	const first = careerStartYear;
	const last = new Date().getFullYear() + 1;
	const span = last - first;
	const percent = (year: number, months: number) => ((year + months / 12 - first) / span) * 100;

	const ticks = Array.from({ length: Math.ceil(span / 4) }, (_, i) => first + i * 4).filter(
		(year) => year < last
	);

	const rows = experience.map((job) => {
		const left = percent(job.start[0], job.start[1] - 1);
		// A finished role ends at the end of its last month; the current one runs to the edge.
		const right = job.end ? percent(job.end[0], job.end[1]) : 100;
		return {
			name: job.short ?? job.company,
			period: formatPeriod(job),
			current: !job.end,
			left,
			width: right - left,
			// Later roles put their label before the bar so it stays inside the chart.
			labelStyle: left > 40 ? `right: calc(${100 - left}% + 10px)` : `left: calc(${right}% + 10px)`
		};
	});
</script>

<figure class="timeline">
	<figcaption>
		<span>Career timeline, {first} — {last - 1}</span>
		<span class="legend"><span aria-hidden="true"></span>Current role</span>
	</figcaption>
	<div class="scroller">
		<div class="chart" aria-hidden="true" style:--years={span}>
			<div class="years"></div>
			{#each ticks as year}
				<div class="tick" style:left="{percent(year, 0)}%"></div>
				<span class="tick-label" style:left="{percent(year, 0)}%">{year}</span>
			{/each}
			<div class="rows">
				{#each rows as row}
					<div class="row" class:current={row.current}>
						<div class="bar" style:left="{row.left}%" style:width="{row.width}%"></div>
						<div class="label" style={row.labelStyle}>
							<span class="name">{row.name}</span><span class="period">{row.period}</span>
						</div>
					</div>
				{/each}
			</div>
		</div>
	</div>
</figure>

<style>
	.timeline {
		margin: 0;
		display: flex;
		flex-direction: column;
		gap: 24px;
		padding: clamp(20px, 3vw, 32px);
		background: var(--surface);
		border: 1px solid var(--rule);
		border-radius: 4px;
	}
	figcaption {
		display: flex;
		flex-wrap: wrap;
		justify-content: space-between;
		gap: 8px 24px;
		font-family: var(--mono);
		font-size: 12px;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		color: var(--muted);
	}
	.legend {
		display: inline-flex;
		align-items: center;
		gap: 10px;
	}
	.legend span {
		width: 18px;
		height: 6px;
		background: var(--accent);
	}
	.scroller {
		overflow-x: auto;
	}
	.chart {
		position: relative;
		min-width: 720px;
		padding-bottom: 32px;
	}
	.years {
		position: absolute;
		inset: 0 0 32px;
		background-image: linear-gradient(90deg, #eeeff1 1px, transparent 1px);
		background-size: calc(100% / var(--years)) 100%;
		border-right: 1px solid #eeeff1;
	}
	.tick {
		position: absolute;
		top: 0;
		bottom: 0;
		width: 1px;
		background: #d2d5da;
	}
	.tick-label {
		position: absolute;
		bottom: 0;
		padding-left: 8px;
		font-family: var(--mono);
		font-size: 11px;
		line-height: 20px;
		color: var(--muted);
	}
	.rows {
		position: relative;
		display: flex;
		flex-direction: column;
	}
	.row {
		position: relative;
		height: 40px;
	}
	.bar {
		position: absolute;
		top: 16px;
		height: 8px;
		background: #7d828c;
		border-radius: 1px;
	}
	.current .bar {
		top: 15px;
		height: 10px;
		background: var(--accent);
	}
	.label {
		position: absolute;
		top: 8px;
		height: 24px;
		display: flex;
		align-items: center;
		gap: 10px;
		padding: 0 6px;
		background: var(--surface);
		white-space: nowrap;
	}
	.name {
		font-size: 14px;
		font-weight: 500;
	}
	.period {
		font-family: var(--mono);
		font-size: 12px;
		color: var(--muted);
	}
	.current .name {
		font-weight: 600;
	}
	.current .period {
		font-weight: 500;
		color: var(--ink);
	}
</style>
