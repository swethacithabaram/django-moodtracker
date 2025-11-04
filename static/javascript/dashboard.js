// ---------------- FullCalendar ----------------
document.addEventListener('DOMContentLoaded', function() {
    var calendarEl = document.getElementById('calendar');

    if (calendarEl) {
        var calendar = new FullCalendar.Calendar(calendarEl, {
            initialView: 'dayGridMonth',    // full month view
            initialDate: new Date(),        // start with current month
            headerToolbar: {
                left: 'prev,next today',
                center: 'title',
                right: 'dayGridMonth'
            },
            navLinks: true,                  // click day/week names
            events: window.calendarData,     // your emojis & dates
            height: 'auto'
        });
        calendar.render();
    }
});


// ---------------- Chart.js ----------------
var ctx = document.getElementById('moodChart');
if (ctx) {
    new Chart(ctx.getContext('2d'), {
        type: 'bar',
        data: {
            labels: chartLabels, // variable passed from template
            datasets: [{
                label: 'Mood Count This Month',
                data: chartValues, // variable passed from template
                backgroundColor: 'rgba(54, 162, 235, 0.6)'
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: { display: false }
            },
            scales: { y: { beginAtZero: true } }
        }
    });
}









