export const actions = {
	create: async ({ cookies, request }) => {
		console.log("Submitting new OD calibration data");
		const data = await request.formData();
		console.log(data);
        const datetime = Date.parse(data.get('date') + "T" + data.get('time'));
        console.log("Parsed datetime:", datetime.toFixed());
        console.log("gonna send",JSON.stringify({
                reactor: data.get('reactor'),
			    OD: parseFloat(data.get('OD')),	
                datetime: datetime.toFixed(),
                experiment_id: parseInt(data.get('experiment')),
                                    }));
		const response = await fetch("http://127.0.0.1:8000/calibrations/add", {
			method: 'POST',
			headers: {
				'Content-Type': 'application/json'
			},
			body: JSON.stringify({
                reactor: data.get('reactor'),
			    OD: parseFloat(data.get('OD')),	
                datetime: datetime.toFixed(),
                experiment_id: parseInt(data.get('experiment')),
                                    })
                                    
        });
        const result = await response.json();
        return result;
}

};
