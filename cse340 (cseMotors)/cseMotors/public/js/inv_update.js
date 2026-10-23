const form = document.querySelector("#updateForm")

form.addEventListener("change", () => {
  const updateBtn = document.getElementById("submit")
  updateBtn.removeAttribute("disabled")
})
