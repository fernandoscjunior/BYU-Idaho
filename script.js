// Get current year functionality
let currentYear = document.getElementById("year")
let today = new Date()
currentYear.innerHTML = `<span>${today.getFullYear()} © Fernando Costa Jr</span>`
