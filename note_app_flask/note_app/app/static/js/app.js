// AJAX: Toggle pin & Delete note
document.addEventListener("DOMContentLoaded", () => {
  const csrf = document.querySelector('meta[name="csrf-token"]')?.content || '';

  document.querySelectorAll(".pin-btn").forEach(btn => {
    btn.addEventListener("click", async () => {
      const id = btn.dataset.id;
      const res = await fetch(`/notes/${id}/toggle-pin`, {
        method: "POST",
        headers: { "X-Requested-With": "XMLHttpRequest", "X-CSRFToken": csrf },
      });
      const data = await res.json();
      const icon = btn.querySelector("i");
      if (data.pinned) {
        icon.classList.remove("bi-pin-angle");
        icon.classList.add("bi-pin-angle-fill", "text-danger");
      } else {
        icon.classList.add("bi-pin-angle");
        icon.classList.remove("bi-pin-angle-fill", "text-danger");
      }
    });
  });

  document.querySelectorAll(".delete-btn").forEach(btn => {
    btn.addEventListener("click", async () => {
      if (!confirm("Bạn chắc chắn muốn xoá ghi chú này?")) return;
      const id = btn.dataset.id;
      const res = await fetch(`/notes/${id}/delete`, {
        method: "POST",
        headers: { "X-Requested-With": "XMLHttpRequest", "X-CSRFToken": csrf },
      });
      if (res.ok) {
        const card = document.getElementById(`note-${id}`);
        if (card) {
          card.style.transition = "opacity .3s";
          card.style.opacity = "0";
          setTimeout(() => card.remove(), 300);
        }
      }
    });
  });
});
