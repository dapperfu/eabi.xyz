<script>
(function () {
  var root = document.documentElement;
  var panel = document.createElement("div");
  panel.id = "speaker-notes";
  root.appendChild(panel);

  function notesHtml() {
    var note = document.querySelector("section[aria-selected] aside.notes");
    if (!note) note = document.querySelector("section aside.notes");
    return note ? note.innerHTML : "";
  }

  function render() {
    if (!root.classList.contains("show-notes")) return;
    panel.innerHTML = notesHtml();
  }

  document.addEventListener("keydown", function (event) {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    if (event.code !== "KeyS") return;
    event.preventDefault();
    event.stopPropagation();
    root.classList.toggle("show-notes");
    render();
  }, true);

  window.addEventListener("hashchange", function () {
    setTimeout(render, 0);
  });
  window.addEventListener("load", render);
})();
</script>
