// Formulario de contacto estático: abre el cliente de correo con los datos
// y muestra el mensaje de confirmación (igual que el aviso del sitio original).
document.querySelectorAll("form.contact-form").forEach(function (f) {
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = new FormData(f);
    var subject = d.get("subject") || "Andes Harvest — contacto web";
    var body = (d.get("name") || "") + " <" + (d.get("email") || "") + ">\n\n" + (d.get("message") || "");
    window.location.href =
      "mailto:sales@andesharvest.com?subject=" + encodeURIComponent(subject) +
      "&body=" + encodeURIComponent(body);
    var note = f.querySelector(".form-note");
    if (note) note.classList.add("show");
  });
});
