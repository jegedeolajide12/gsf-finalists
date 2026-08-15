const sidebar = document.getElementById("sidebar");
const overlay = document.getElementById("overlay");
const hamburger = document.getElementById("hamburger");

// Sidebar toggle functions
function openSidebar() {
    sidebar.classList.add("open");
    overlay.classList.add("active");
}

function closeSidebar() {
    sidebar.classList.remove("open");
    overlay.classList.remove("active");
}

hamburger.addEventListener("click", openSidebar);
overlay.addEventListener("click", closeSidebar);

// Close sidebar on desktop resize
window.addEventListener("resize", () => {
    if (window.innerWidth > 768) {
        closeSidebar();
    }
});

// Delete confirmation modal
const deleteModal = document.getElementById("deleteModal");
const deleteForm = document.getElementById("deleteForm");
const deleteName = document.getElementById("deleteFinalistName");
const cancelDelete = document.getElementById("cancelDelete");

// Open modal when a delete button is clicked
document.querySelectorAll(".delete-trigger").forEach((btn) => {
    btn.addEventListener("click", (e) => {
        e.preventDefault();
        const finalistId = btn.dataset.deleteUrl;
        const finalistName = btn.dataset.finalistName;
        deleteForm.action = finalistId;
        deleteName.textContent = finalistName;
        deleteModal.classList.add("active");
    });
});

// Close modal when cancel is clicked
cancelDelete.addEventListener("click", () => {
    deleteModal.classList.remove("active");
});

// Close modal when clicking outside the modal box
deleteModal.addEventListener("click", (e) => {
    if (e.target === deleteModal) {
        deleteModal.classList.remove("active");
    }
});

// Close modal on Escape key
document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && deleteModal.classList.contains("active")) {
        deleteModal.classList.remove("active");
    }
});