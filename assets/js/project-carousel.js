(function () {
  var carousel = document.querySelector("[data-project-carousel]");
  var slides = carousel.querySelectorAll("[data-carousel-slide]");
  var indicators = carousel.querySelectorAll("[data-carousel-indicator]");
  var controls = carousel.querySelector("[data-carousel-controls]");
  var status = carousel.querySelector("[data-carousel-status]");
  var previous = carousel.querySelector("[data-carousel-previous]");
  var next = carousel.querySelector("[data-carousel-next]");
  var toggle = carousel.querySelector("[data-carousel-toggle]");
  var motion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var playing = !motion.matches;
  var visible = false;
  var hovered = false;
  var focused = false;
  var timer;
  var current = 0;

  function showSlide(index, announce) {
    current = (index + slides.length) % slides.length;
    slides.forEach(function (slide, i) {
      var active = i === current;
      slide.toggleAttribute("data-active", active);
      slide.inert = !active;
      indicators[i].setAttribute("aria-current", String(active));
    });
    if (announce) {
      status.textContent = (current + 1) + " of " + slides.length + ": " +
        slides[current].querySelector("h3").textContent;
    }
    schedule();
  }

  function schedule() {
    window.clearTimeout(timer);
    if (playing && visible && !hovered && !focused && !document.hidden) {
      timer = window.setTimeout(function () {
        showSlide(current + 1, false);
      }, 5000);
    }
  }

  function setPlaying(enabled) {
    playing = enabled;
    toggle.textContent = playing ? "Pause" : "Play";
    toggle.setAttribute("aria-label", playing ? "Pause project rotation" : "Play project rotation");
    schedule();
  }

  if (slides.length < 2) {
    return;
  }

  previous.addEventListener("click", function () {
    showSlide(current - 1, true);
  });
  next.addEventListener("click", function () {
    showSlide(current + 1, true);
  });
  indicators.forEach(function (indicator, index) {
    indicator.addEventListener("click", function () {
      showSlide(index, true);
    });
  });
  toggle.addEventListener("click", function () {
    setPlaying(!playing);
  });
  carousel.addEventListener("pointerenter", function (event) {
    if (event.pointerType === "mouse") {
      hovered = true;
      schedule();
    }
  });
  carousel.addEventListener("pointerleave", function (event) {
    if (event.pointerType === "mouse") {
      hovered = false;
      schedule();
    }
  });
  carousel.addEventListener("focusin", function () {
    focused = true;
    schedule();
  });
  carousel.addEventListener("focusout", function (event) {
    focused = carousel.contains(event.relatedTarget);
    schedule();
  });
  document.addEventListener("visibilitychange", schedule);
  motion.addEventListener("change", function (event) {
    if (event.matches) {
      setPlaying(false);
    }
  });

  var observer = new IntersectionObserver(function (entries) {
    visible = entries[0].isIntersecting;
    schedule();
  }, { threshold: 0.15 });
  observer.observe(carousel.querySelector(".project-carousel__stage"));

  showSlide(0, false);
  setPlaying(playing);
  carousel.setAttribute("data-carousel-ready", "");
  previous.hidden = false;
  next.hidden = false;
  controls.hidden = false;
}());
