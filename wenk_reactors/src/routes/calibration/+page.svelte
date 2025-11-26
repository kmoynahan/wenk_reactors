<script lang="ts">
	import { DatePicker } from '@skeletonlabs/skeleton-svelte';
	import {
		Combobox,
		Portal,
		type ComboboxRootProps,
		useListCollection
	} from '@skeletonlabs/skeleton-svelte';
	const data = [
		{ label: 'Apple', value: 'apple' },
		{ label: 'Banana', value: 'banana' },
		{ label: 'Orange', value: 'orange' },
		{ label: 'Carrot', value: 'carrot' },
		{ label: 'Broccoli', value: 'broccoli' },
		{ label: 'Spinach', value: 'spinach' }
	];

	let items = $state(data);

	const collection = $derived(
		useListCollection({
			items: items,
			itemToString: (item) => item.label,
			itemToValue: (item) => item.value
		})
	);

	const onOpenChange = () => {
		items = data;
	};

	const onInputValueChange: ComboboxRootProps['onInputValueChange'] = (event) => {
		const filtered = data.filter((item) =>
			item.value.toLowerCase().includes(event.inputValue.toLowerCase())
		);
		if (filtered.length > 0) {
			items = filtered;
		} else {
			items = data;
		}
	};
</script>

<div class="grid grid-rows-[auto_1fr_auto]">
	<!-- Header -->
	<header class="p-4 h2">Input calibration OD</header>
	<!-- Page -->
	<div class="container mx-auto grid grid-cols-1 xl:grid-cols-[200px_minmax(0px,_1fr)_200px]">
		<!-- Sidebar (Left) -->
		<!-- NOTE: hidden in smaller screen sizes -->
		<aside class="sticky top-0 col-span-1 hidden h-screen bg-yellow-500 p-4 xl:block">
			(sidebar)
		</aside>
		<!-- Main -->
		<main class="col-span-1 space-y-4 p-4">
			<form method="POST" action="?/create" class="mx-auto w-full max-w-md space-y-4">
				<label class="h3" for="select_reactor">Reactor</label>
				<select id="select_reactor" name="reactor" class="input">
					<option value="0.0">0.0</option>
					<option value="0.1">0.1</option>
					<option value="0.2">0.2</option>
					<option value="0.3">0.3</option>
				</select>
				<label class="label">
					<span class="h3">OD</span>
					<input
						class="input"
						type="number"
						name="OD"
						step="0.01"
						placeholder="e.g., 0.10"
						required
					/>
				</label>
				<label class="label">
					<span class="h3">Experiment</span>
					<input class="input" type="number" name="experiment" required />
				</label>
				<label class="label">
					<span class="h3">Time</span>
					<input class="input" type="time" name="time" placeholder="HH:MM" required /></label
				>
				<label class="label">
					<span class="h3">Date</span>
					<input class="input" type="date" name="date" />
				</label>
				<fieldset class="flex justify-end">
					<!-- Button -->
					<button type="submit" class="btn preset-outlined-surface-300-700">Submit</button>
				</fieldset>
			</form>

			<p class="h-[512px] bg-purple-500 p-4">Paragraph 1</p>
			<p class="h-[512px] bg-purple-500 p-4">Paragraph 3</p>
		</main>
		<!-- Sidebar (Right) -->
		<!-- NOTE: hidden in smaller screen sizes -->
		<aside class="sticky top-0 col-span-1 hidden h-screen bg-yellow-500 p-4 xl:block">
			(sidebar)
		</aside>
	</div>
	<!-- Footer -->
	<footer class="bg-blue-500 p-4">(footer)</footer>
</div>
