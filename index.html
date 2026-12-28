<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Telco customer churn</title>
<h1>Telco customer churn</h1>
<form id="predict">
  <label>Tenure (months) <input name="tenure" type="number" min="0" value="2" required></label>
  <label>Monthly charges <input name="MonthlyCharges" type="number" min="0" step="any" value="70.5" required></label>
  <label>Total charges (optional) <input name="TotalCharges" type="number" min="0" step="any" value="141.0"></label>
  <label>Contract
    <select name="Contract">
      <option>Month-to-month</option>
      <option>One year</option>
      <option>Two year</option>
    </select>
  </label>
  <button>Predict</button>
</form>
<p id="result" role="status"></p>
<script>
document.querySelector('#predict').addEventListener('submit', async event => {
  event.preventDefault();
  const fields = new FormData(event.currentTarget);
  const total = fields.get('TotalCharges');
  const result = document.querySelector('#result');
  result.textContent = 'Loading…';
  try {
    const response = await fetch('http://127.0.0.1:8000/predict', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({
        tenure: Number(fields.get('tenure')),
        MonthlyCharges: Number(fields.get('MonthlyCharges')),
        TotalCharges: total === '' ? null : Number(total),
        Contract: fields.get('Contract')
      })
    });
    if (!response.ok) throw new Error('HTTP ' + response.status);
    const data = await response.json();
    result.textContent = 'Churn: ' + data.prediction +
      ' (' + (data.churn_probability * 100).toFixed(1) + '%)';
  } catch (error) {
    result.textContent = 'Prediction unavailable. ' + error.message;
  }
});
</script>
</html>
