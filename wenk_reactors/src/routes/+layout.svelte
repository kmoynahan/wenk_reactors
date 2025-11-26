<script lang="ts">
	import './layout.css';
	import favicon from '$lib/assets/favicon.svg';
	import { AppBar } from '@skeletonlabs/skeleton-svelte';
	import { CalendarIcon, CircleUserIcon, MenuIcon, SearchIcon } from '@lucide/svelte';
	let { children } = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>
<AppBar>
	<AppBar.Toolbar class="grid-cols-[1fr_2fr_1fr]">
		<AppBar.Lead class="flex justify-start gap-2">
			<a class="h3" href="/">Home</a>
			<div class="h3">&nbsp;|&nbsp;</div>
			<a class="h3" href="/calibration">Calibration</a>
		</AppBar.Lead>
		<AppBar.Headline class="flex justify-center">
			<h1 class="h1">Wenk Lab Reactors</h1>
		</AppBar.Headline>
		<AppBar.Trail class="justify-end">
			<button type="button" class="btn-icon hover:preset-tonal"
				><SearchIcon class="size-6" /></button
			>
			<button type="button" class="btn-icon hover:preset-tonal"
				><CalendarIcon class="size-6" /></button
			>
			<button type="button" class="btn-icon hover:preset-tonal"
				><CircleUserIcon class="size-6" /></button
			>
		</AppBar.Trail>
	</AppBar.Toolbar>
</AppBar>
{@render children()}
