/**
 * DevRise Solutions – Contact Page JavaScript
 * Handles form submission with AJAX
 */

document.addEventListener("DOMContentLoaded", () => {
  // Initialize Lucide icons
  if (window.lucide) {
    lucide.createIcons();
  }

  initContactForm();
});

/* ═══════════════ CONTACT FORM ═══════════════ */
function initContactForm() {
  const form = document.getElementById("contactForm");
  const successMsg = document.getElementById("successMessage");
  const errorMsg = document.getElementById("errorMessage");
  const submitBtn = document.getElementById("submitBtn");
  const btnText = submitBtn.querySelector(".btn-text");
  const btnLoader = submitBtn.querySelector(".btn-loader");

  if (!form) return;

  // Handle form submission
  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    // Hide previous messages
    if (successMsg) successMsg.style.display = "none";
    if (errorMsg) errorMsg.style.display = "none";

    // Show loading state
    form.classList.add("form-submitting");
    if (btnText) btnText.style.display = "none";
    if (btnLoader) btnLoader.style.display = "inline-flex";
    if (window.lucide) lucide.createIcons();

    try {
      const formData = new FormData(form);

      const response = await fetch(form.action, {
        method: "POST",
        body: formData,
        headers: {
          "X-Requested-With": "XMLHttpRequest",
        },
      });

      const data = await response.json();

      if (data.success) {
        // Show success message
        if (successMsg) {
          successMsg.style.display = "flex";
          if (window.lucide) lucide.createIcons();

          // Scroll to success message
          successMsg.scrollIntoView({ behavior: "smooth", block: "center" });
        }

        // Reset form
        form.reset();

        // Optional: Hide success message after 10 seconds
        setTimeout(() => {
          if (successMsg) successMsg.style.display = "none";
        }, 10000);
      } else {
        // Show error message
        if (errorMsg) {
          const errorText = errorMsg.querySelector("span");
          if (errorText) {
            errorText.textContent =
              data.message || "Something went wrong. Please try again.";
          }
          errorMsg.style.display = "flex";
          if (window.lucide) lucide.createIcons();

          // Scroll to error message
          errorMsg.scrollIntoView({ behavior: "smooth", block: "center" });
        }
      }
    } catch (error) {
      console.error("Form submission error:", error);

      // Show error message
      if (errorMsg) {
        const errorText = errorMsg.querySelector("span");
        if (errorText) {
          errorText.textContent =
            "Network error. Please check your connection and try again.";
        }
        errorMsg.style.display = "flex";
        if (window.lucide) lucide.createIcons();

        // Scroll to error message
        errorMsg.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    } finally {
      // Reset loading state
      form.classList.remove("form-submitting");
      if (btnText) btnText.style.display = "inline-flex";
      if (btnLoader) btnLoader.style.display = "none";
      if (window.lucide) lucide.createIcons();
    }
  });
}