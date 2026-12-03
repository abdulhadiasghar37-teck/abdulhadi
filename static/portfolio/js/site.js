document.addEventListener("DOMContentLoaded", () => {
  const menuToggle = document.querySelector(".menu-toggle");
  const navigation = document.querySelector("#primary-navigation");
  const navLinks = document.querySelectorAll(".nav-links a");

  const closeMenu = () => {
    if (!menuToggle || !navigation) return;
    navigation.dataset.open = "false";
    menuToggle.setAttribute("aria-expanded", "false");
    menuToggle.setAttribute("aria-label", "Open navigation menu");
    menuToggle.innerHTML = '<span aria-hidden="true">☰</span>';
  };

  menuToggle?.addEventListener("click", () => {
    const isOpen = navigation.dataset.open === "true";
    navigation.dataset.open = String(!isOpen);
    menuToggle.setAttribute("aria-expanded", String(!isOpen));
    menuToggle.setAttribute(
      "aria-label",
      isOpen ? "Open navigation menu" : "Close navigation menu",
    );
    menuToggle.innerHTML = isOpen
      ? '<span aria-hidden="true">☰</span>'
      : '<span aria-hidden="true">×</span>';
  });
  navLinks.forEach((link) => link.addEventListener("click", closeMenu));

  document.querySelectorAll(".project-preview-trigger").forEach((button) => {
    const dialog = document.getElementById(button.getAttribute("aria-controls"));
    const closeButton = dialog?.querySelector(".project-gallery-close");
    if (!dialog || !closeButton) return;

    button.addEventListener("click", () => dialog.showModal());
    closeButton.addEventListener("click", () => dialog.close());
    const zoomControl = dialog.querySelector("[data-gallery-zoom]");
    zoomControl?.addEventListener("click", () => {
      const isZoomed = zoomControl.classList.toggle("is-zoomed");
      zoomControl.setAttribute("aria-pressed", String(isZoomed));
      zoomControl.setAttribute(
        "aria-label",
        isZoomed ? "Zoom out of image" : "Zoom in on image",
      );
    });

    const mainImage = dialog.querySelector("[data-gallery-main-image]");
    dialog.querySelectorAll("[data-gallery-thumbnail]").forEach((thumbnail) => {
      thumbnail.addEventListener("click", () => {
        if (!mainImage || !zoomControl) return;
        mainImage.src = thumbnail.dataset.imageUrl;
        mainImage.alt = thumbnail.dataset.imageAlt;
        zoomControl.classList.remove("is-zoomed");
        zoomControl.setAttribute("aria-pressed", "false");
        zoomControl.setAttribute("aria-label", "Zoom in on image");
        dialog.querySelectorAll("[data-gallery-thumbnail]").forEach((item) => {
          const isSelected = item === thumbnail;
          item.classList.toggle("is-active", isSelected);
          item.setAttribute("aria-current", String(isSelected));
        });
      });
    });

    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) dialog.close();
    });
  });

  if ("IntersectionObserver" in window) {
    const sectionObserver = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((entry) => entry.isIntersecting)
          .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
        if (!visible) return;
        navLinks.forEach((link) => {
          link.classList.toggle(
            "active",
            link.getAttribute("href") === `#${visible.target.id}`,
          );
        });
      },
      { rootMargin: "-25% 0px -60% 0px", threshold: [0, 0.15, 0.35, 0.6] },
    );
    document.querySelectorAll("main section[id]").forEach((section) => {
      sectionObserver.observe(section);
    });

    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      { threshold: 0.05 },
    );
    document.querySelectorAll(".reveal").forEach((element) => {
      revealObserver.observe(element);
    });
  } else {
    document.querySelectorAll(".reveal").forEach((element) => {
      element.classList.add("is-visible");
    });
  }
});
