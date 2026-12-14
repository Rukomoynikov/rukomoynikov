<script lang="ts">
	let {
		label,
		link
	}: {
		label: string;
		link: { label: string; href: string };
	} = $props();

	const email = 'rukomoynikov@gmail.com';
	const profiles = [
		['LinkedIn', 'https://uk.linkedin.com/in/max-rukomoynikov-2a4b0510'],
		['GitHub', 'https://github.com/Rukomoynikov'],
		['X / Twitter', 'https://x.com/MRukomoynikov']
	];
</script>

<section id="contact" class="contact" aria-labelledby="contact-title">
	<div class="wrap contact-inner">
		<span class="contact-label">{label}</span>
		<h2 id="contact-title">Get in touch</h2>
		<p>Open to work — get in touch about a role.</p>
		<a class="email" href="mailto:{email}">{email}</a>
		<div class="links">
			<a class="whatsapp" href="https://wa.me/447507792326">Drop me a message in WhatsApp</a>
			{#each profiles as [name, href]}
				<a {href}>{name} <span aria-hidden="true">↗</span></a>
			{/each}
			<a href={link.href}>{link.label} <span aria-hidden="true">→</span></a>
		</div>
	</div>
</section>

<style>
	.contact {
		background: var(--accent);
		color: var(--ink);
	}
	.contact-inner {
		display: flex;
		flex-direction: column;
		gap: 24px;
		padding-block: clamp(64px, 8vw, 112px);
	}
	.contact-label {
		font-family: var(--mono);
		font-size: 13px;
		letter-spacing: 0.08em;
	}
	.contact-inner h2 {
		margin: 0;
		font-family: var(--display);
		font-weight: 600;
		font-size: clamp(56px, 9vw, 136px);
		line-height: 0.92;
		letter-spacing: -0.045em;
	}
	.contact-inner p {
		margin: 8px 0 0;
		max-width: 560px;
		font-size: 20px;
		line-height: 1.5;
	}
	.email {
		align-self: flex-start;
		max-width: 100%;
		margin-top: 16px;
		font-family: var(--display);
		font-weight: 500;
		font-size: clamp(26px, 4.4vw, 64px);
		line-height: 1.15;
		letter-spacing: -0.03em;
		text-decoration-thickness: 3px;
		text-underline-offset: 10px;
		overflow-wrap: anywhere;
	}
	.links {
		display: flex;
		flex-wrap: wrap;
		gap: 8px 32px;
		margin-top: 24px;
		font-size: 16px;
		font-weight: 600;
	}
	.links a {
		display: inline-flex;
		align-items: center;
		gap: 6px;
		min-height: 44px;
		text-decoration: none;
	}
	.whatsapp {
		padding-inline: 16px;
		border: 1px solid currentColor;
		border-radius: 6px;
	}
	.whatsapp:hover {
		background: var(--ink);
		color: var(--accent);
	}
</style>
