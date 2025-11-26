<script>
	import { onMount } from 'svelte';
	import Chart from 'chart.js/auto';
	import * as d3 from 'd3';
	import { Plot, AxisX, AxisY, Line, Pointer, RuleX, RuleY, Text, Dot } from 'svelteplot';

	let div = $state();
	let d3data = $state(d3.ticks(-2, 2, 200).map(Math.sin));
	let c415chartDiv = $state();
	let reactorCharts = $state({});
	let chartWidth = $state(800);
	let chartHeight = $state(800);

	$effect(() => {
		console.log('chartWidth', chartWidth);
	});

	let olddata;
	/** @type {import('./$types').PageProps} */
	let { data } = $props();

	onMount(async () => {
		console.log(data);
		olddata = await data['0.1']['OD'];

		console.log('oldData', olddata);
	});
</script>

<main class="col-span-1 space-y-4 p-4">
	{#each Object.keys(data) as key}
		<div class="flex flex-row">
			<div class="bg-green h-[1200px] min-w-0 basis-3/4 px-4">
				<div class="w-full" bind:clientWidth={chartWidth} height={1200}>
					<h2 class="flex h-[60px] items-end text-left h2">OD</h2>

					<Plot width={chartWidth} height={540} style="overflow: visible;">
						<AxisX tickFontSize="18px" titleFontSize="20px" />
						<AxisY tickFontSize="18px" titleFontSize="0px" />
						<Line data={data[key].OD} x="Date" y="OD" titleFontSize="24px" />
						<Pointer data={data[key].OD} x="Date" y="OD" maxDistance={30}>
							{#snippet children({ data })}
								{#if data.length > 0}
									<RuleX {data} x="Date" opacity="0.3" />
									<RuleY {data} y="OD" opacity="0.3" />
									<AxisX
										data={data.map((d) => d.Date)}
										tickFontSize="20px"
										dy={-30}
										tickFormat="MMM D, YYYY"
									/>
									<Text
										{data}
										x="Date"
										y="OD"
										dx={-25}
										dy={-20}
										fontSize="20px"
										text={(d) => d.OD.toFixed(2)}
									/>
									<Dot {data} x="Date" y="OD" fill r={5} />
								{/if}
							{/snippet}
						</Pointer>
					</Plot>

					<h2 class="flex h-[60px] items-end text-left h2">Pump Speed</h2>
					<Plot
						width={chartWidth}
						y={{ domain: [0, Math.max(...data[key].pump_speed.map((d) => d.speed)) * 1.25] }}
						height={540}
						style="overflow: visible;"
					>
						<AxisX tickFontSize="18px" titleFontSize="20px" />
						<AxisY tickFontSize="18px" titleFontSize="0px" />
						<Line data={data[key].pump_speed} x="Date" y="speed" titleFontSize="24px" />
						<Pointer data={data[key].pump_speed} x="Date" y="speed" maxDistance={30}>
							{#snippet children({ data })}
								{#if data.length > 0}
									<RuleX {data} x="Date" opacity="0.3" />
									<RuleY {data} y="speed" opacity="0.3" />
									<AxisX
										data={data.map((d) => d.Date)}
										tickFontSize="20px"
										dy={-30}
										tickFormat="MMM D, YYYY"
									/>
									<Text
										{data}
										x="Date"
										y="speed"
										dx={-25}
										dy={-20}
										fontSize="20px"
										text={(d) => d.speed.toFixed()}
									/>
									<Dot {data} x="Date" y="speed" fill r={5} />
								{/if}
							{/snippet}
						</Pointer>
					</Plot>
				</div>
			</div>

			<div class="w-full min-w-[300px] basis-1/4 card preset-outlined-primary-500 p-4 text-left">
				<h2 class="text-center h2">Reactor {key}</h2>
				<hr class="hr" />
				<ul class="list-inside list-none space-y-2 text-2xl">
					<li>Current OD: {data[key].OD[0].OD.toFixed(3)}</li>
					<li>
						Current Pump Speed: {data[key].pump_speed[
							data[key].pump_speed.length - 1
						].speed.toFixed()} Hz
					</li>
					<li>Lorem ipsum dolor sit</li>
				</ul>
			</div>
		</div>
	{/each}
</main>

<style>
	.chart-container {
		position: relative;

		width: 100%;
	}
</style>
