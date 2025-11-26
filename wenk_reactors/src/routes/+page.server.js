//http://127.0.0.1:8000/experiments/1/measurements
export async function load({ params }) {
	const response = await fetch("http://127.0.0.1:8000/experiments/2/data").then(response => {
		return response.json();
	}).then(data => {
		Object.keys(data).forEach(key => {
			console.log("Processing key:", key);
			console.log(data[key]);
			// have to go one deeper to get to measurements
			Object.keys(data[key]).forEach(category => {
				data[key][category].forEach(measurement => {
				measurement.Date = new Date(measurement.datetime);
				});
			});
		});
		
		console.log("Fetched data:", data);
		return data;
	});

	return response;
}