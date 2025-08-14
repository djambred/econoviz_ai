
(function() {
  if (!window.ECON_LABELS || !window.ECON_SERIES) return;
  const ctx = document.getElementById('econChart');
  if (!ctx) return;
  new Chart(ctx, {
    type: 'line',
    data: {
      labels: window.ECON_LABELS,
      datasets: [
        { label: 'CPI (indeks)', data: window.ECON_SERIES.cpi, tension: 0.2 },
        { label: 'Pertumbuhan PDB (% y/y)', data: window.ECON_SERIES.gdp_growth, tension: 0.2 },
        { label: 'Pengangguran (%)', data: window.ECON_SERIES.unemployment_rate, tension: 0.2 },
      ]
    },
    options: {
      responsive: true,
      interaction: { mode: 'index', intersect: false },
      plugins: {
        legend: { position: 'bottom' },
        title: { display: false }
      },
      scales: {
        x: { ticks: { maxRotation: 0 } },
        y: { beginAtZero: false }
      }
    }
  });
})();
