const $ = (selector, scope = document) => scope.querySelector(selector);
const $$ = (selector, scope = document) => [...scope.querySelectorAll(selector)];

const state = {
  data: null,
  category: "全部",
  query: "",
  sort: "category",
  order: new Map(),
};

const THEME_STORAGE_KEY = "seu-learning-materials-theme";
const THEME_DEFAULT = "dark";
const THEME_LABELS = { dark: "深色", light: "浅色" };
const THEME_COLORS = { dark: "#0d1411", light: "#f4f3ed" };
const THEME_RIPPLE_FALLBACK_MS = 900;
let themeTransitioning = false;

function currentTheme() {
  return document.documentElement.dataset.theme === "light" ? "light" : "dark";
}

function updateThemeButton(theme) {
  const button = $("#theme-toggle");
  if (!button) return;
  const next = theme === "dark" ? "light" : "dark";
  const currentLabel = THEME_LABELS[theme];
  const nextLabel = THEME_LABELS[next];
  button.setAttribute("aria-label", `当前${currentLabel}主题，切换到${nextLabel}主题`);
  button.title = `切换到${nextLabel}主题`;
  const label = $("#theme-label");
  if (label) label.textContent = currentLabel;
}

function applyTheme(theme, persist = true) {
  const normalized = theme === "light" ? "light" : "dark";
  document.documentElement.dataset.theme = normalized;
  if (persist) {
    try {
      localStorage.setItem(THEME_STORAGE_KEY, normalized);
    } catch (error) {
      // localStorage 不可用时仍切换当前页面主题
    }
  }
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.setAttribute("content", THEME_COLORS[normalized]);
  updateThemeButton(normalized);
}

function runThemeRipple(next, x, y, radius) {
  const overlay = document.createElement("div");
  overlay.className = "theme-ripple";
  overlay.dataset.theme = next;
  overlay.setAttribute("aria-hidden", "true");
  overlay.style.setProperty("--theme-origin-x", `${x}px`);
  overlay.style.setProperty("--theme-origin-y", `${y}px`);
  overlay.style.setProperty("--theme-circle-radius", `${radius}px`);
  document.body.appendChild(overlay);
  themeTransitioning = true;
  let finished = false;
  const finish = () => {
    if (finished) return;
    finished = true;
    applyTheme(next);
    requestAnimationFrame(() => {
      overlay.remove();
      themeTransitioning = false;
    });
  };
  overlay.addEventListener("animationend", finish, { once: true });
  window.setTimeout(finish, THEME_RIPPLE_FALLBACK_MS);
}

function toggleTheme(event) {
  if (themeTransitioning) return;
  const button = event.currentTarget;
  const next = currentTheme() === "dark" ? "light" : "dark";
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion) {
    applyTheme(next);
    return;
  }
  const rect = button.getBoundingClientRect();
  const x = Math.round(rect.left + rect.width / 2);
  const y = Math.round(rect.top + rect.height / 2);
  const radius = Math.ceil(Math.hypot(Math.max(x, window.innerWidth - x), Math.max(y, window.innerHeight - y)));
  const root = document.documentElement;
  root.style.setProperty("--theme-origin-x", `${x}px`);
  root.style.setProperty("--theme-origin-y", `${y}px`);
  root.style.setProperty("--theme-circle-radius", `${radius}px`);
  if (typeof document.startViewTransition === "function") {
    themeTransitioning = true;
    const transition = document.startViewTransition(() => applyTheme(next));
    if (transition && transition.finished) {
      transition.finished.finally(() => {
        themeTransitioning = false;
      });
    } else {
      themeTransitioning = false;
    }
    return;
  }
  runThemeRipple(next, x, y, radius);
}


const JELLY_SELECTOR = 'button, a[href], summary, select, input[type="search"]';
const JELLY_REDUCED_QUERY = "(prefers-reduced-motion: reduce)";
let jellyActive = null;

function jellyTarget(event) {
  const target = event.target;
  return target instanceof Element ? target.closest(JELLY_SELECTOR) : null;
}

function startJelly(element) {
  if (!element || element.matches("[disabled]")) return;
  if (window.matchMedia(JELLY_REDUCED_QUERY).matches) return;
  if (jellyActive === element) return;
  if (jellyActive) releaseJelly(jellyActive);
  element.classList.remove("is-jelly-released");
  element.classList.add("is-jelly-pressed");
  jellyActive = element;
}

function releaseJelly(element) {
  if (!element || element !== jellyActive) return;
  element.classList.remove("is-jelly-pressed");
  element.classList.add("is-jelly-released");
  jellyActive = null;
  element.addEventListener("animationend", () => element.classList.remove("is-jelly-released"), { once: true });
}

function initJelly() {
  document.addEventListener("pointerdown", (event) => {
    if (event.pointerType === "mouse" && event.button !== 0) return;
    startJelly(jellyTarget(event));
  }, true);
  document.addEventListener("pointerup", () => {
    if (jellyActive) releaseJelly(jellyActive);
  }, true);
  document.addEventListener("pointercancel", () => {
    if (jellyActive) {
      jellyActive.classList.remove("is-jelly-pressed");
      jellyActive = null;
    }
  }, true);
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Enter" && event.key !== " ") return;
    startJelly(jellyTarget(event));
  });
  document.addEventListener("keyup", (event) => {
    if (event.key !== "Enter" && event.key !== " ") return;
    if (jellyActive) releaseJelly(jellyActive);
  });
}

function initTheme() {
  let saved = null;
  try {
    saved = localStorage.getItem(THEME_STORAGE_KEY);
  } catch (error) {
    saved = null;
  }
  const theme = saved === "light" || saved === "dark" ? saved : THEME_DEFAULT;
  applyTheme(theme, false);
  const button = $("#theme-toggle");
  if (button) button.addEventListener("click", toggleTheme);
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function formatNumber(value) {
  return Number(value || 0).toLocaleString("zh-CN");
}

function externalLink(url, label) {
  return `<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(label)} <span aria-hidden="true">↗</span></a>`;
}

function setStats(stats) {
  $('[data-stat="categories"]').textContent = formatNumber(stats.categories);
  $('[data-stat="courses"]').textContent = formatNumber(stats.courses);
  $('[data-stat="external_courses"]').textContent = formatNumber(stats.external_courses);
  $('[data-stat="files"]').textContent = formatNumber(stats.files);
  $('[data-stat="bytes"]').textContent = stats.human_bytes || "—";
}

function renderCategoryChips() {
  const target = $("#category-chips");
  const categories = [{ name: "全部", courses: state.data.stats.courses }, ...state.data.categories];
  target.innerHTML = categories
    .map((category) => {
      const active = state.category === category.name;
      return `<button class="chip" type="button" data-category="${escapeHtml(category.name)}" aria-pressed="${active}">
        ${escapeHtml(category.name)}<span class="chip-count">${formatNumber(category.courses)}</span>
      </button>`;
    })
    .join("");
}

function visibleCourses() {
  const query = state.query.trim().toLowerCase();
  const list = state.data.courses.filter((course) => {
    if (state.category !== "全部" && course.college !== state.category) return false;
    if (!query) return true;
    const haystack = [course.name, course.college, course.path, ...(course.subdirs || [])].join(" ").toLowerCase();
    return haystack.includes(query);
  });

  if (state.sort === "category") {
    list.sort((a, b) => {
      const order = state.order;
      return (order.get(a.college) ?? 999) - (order.get(b.college) ?? 999) || a.name.localeCompare(b.name, "zh-CN");
    });
  } else if (state.sort === "updated") {
    list.sort((a, b) => (b.last_update || "").localeCompare(a.last_update || "") || a.name.localeCompare(b.name, "zh-CN"));
  } else if (state.sort === "files") {
    list.sort((a, b) => b.files - a.files || a.name.localeCompare(b.name, "zh-CN"));
  }
  return list;
}

function renderCourses() {
  const list = visibleCourses();
  const grid = $("#course-grid");
  const empty = $("#empty-state");
  const count = $("#result-count");
  const total = state.data.stats.courses;

  count.textContent = list.length === total
    ? `共 ${formatNumber(total)} 个课程 / 项目`
    : `找到 ${formatNumber(list.length)} 个课程 / 项目（共 ${formatNumber(total)} 个）`;

  if (!list.length) {
    grid.innerHTML = "";
    empty.hidden = false;
    return;
  }
  empty.hidden = true;

  grid.innerHTML = list
    .map((course) => {
      const external = course.external === true;
      const subdirs = external ? (course.source_path || "") : (course.subdirs || []).slice(0, 4).join(" · ");
      const open = external
        ? `<a class="course-card course-card-external" href="${escapeHtml(course.url)}" target="_blank" rel="noopener noreferrer">`
        : `<button class="course-card" type="button" data-course-id="${escapeHtml(course.id)}">`;
      const close = external ? "</a>" : "</button>";
      const meta = external
        ? `<span>外部项目</span><span>${escapeHtml(course.source_name)}</span>`
        : `<span>${formatNumber(course.files)} 个文件</span><span>${escapeHtml(course.human_bytes)}</span>`;
      return `${open}
        <span class="course-card-top">
          <span class="course-college">${escapeHtml(course.college)}</span>
          <span class="course-updated">${escapeHtml(course.last_update || "—")}</span>
        </span>
        <h3>${escapeHtml(course.name)}</h3>
        ${subdirs ? `<p class="course-subdirs">${escapeHtml(subdirs)}</p>` : ""}
        <span class="course-meta">${meta}</span>
        <span class="course-arrow" aria-hidden="true">↗</span>
      ${close}`;
    })
    .join("");
}

function openCourse(id) {
  const course = state.data.courses.find((item) => item.id === id);
  if (!course) return;
  const dialog = $("#course-dialog");
  $("#dialog-college").textContent = `${course.college} · 课程 / 项目`;
  $("#dialog-title").textContent = course.name;
  $("#dialog-stats").innerHTML = `
    <div><dt>文件数</dt><dd>${formatNumber(course.files)}</dd></div>
    <div><dt>资料体积</dt><dd>${escapeHtml(course.human_bytes)}</dd></div>
    <div><dt>最后更新</dt><dd>${escapeHtml(course.last_update || "—")}</dd></div>
    <div><dt>仓库路径</dt><dd>${escapeHtml(course.path)}</dd></div>
  `;
  const subdirs = course.subdirs || [];
  $("#dialog-subdirs").textContent = subdirs.length ? subdirs.join(" · ") : "本课程根目录（无子目录）";
  const exts = Object.entries(course.exts || {}).sort((a, b) => b[1] - a[1]);
  $("#dialog-exts").textContent = exts.length ? exts.map(([ext, count]) => `${ext} × ${count}`).join(" · ") : "暂无统计";
  $("#dialog-readme").href = course.readme_url;
  $("#dialog-repo").href = course.url;
  if (typeof dialog.showModal === "function") {
    dialog.showModal();
  } else {
    dialog.setAttribute("open", "");
  }
}

function renderReferences() {
  const { unpulled = [], tools = [], urls = [] } = state.data.references || {};
  $("#tool-count").textContent = tools.length;
  $("#url-count").textContent = urls.length;

  $("#tool-list").innerHTML = tools
    .map((item) => `<li>${externalLink(item.url, item.name)}<small>${escapeHtml(item.desc)}</small></li>`)
    .join("");

  if (urls.length) {
    $("#url-list").innerHTML = urls
      .map((item) => `<li>${externalLink(item.url, item.name)}<small>${escapeHtml(item.desc)}</small></li>`)
      .join("");
  } else {
    $("#url-list").innerHTML = "<li><small>暂无常用网址。</small></li>";
  }

}

function renderReleases() {
  const target = $("#release-list");
  const releases = state.data.releases || [];
  target.innerHTML = releases
    .map((release) => {
      const assets = (release.assets || []).map((asset) => `<span>${escapeHtml(asset.name)}</span>`).join("");
      return `<div class="release-item">${externalLink(release.url, release.name)}<p>${escapeHtml(release.note)}</p>${assets ? `<div class="release-assets">${assets}</div>` : ""}</div>`;
    })
    .join("");
}

function bindEvents() {
  $("#category-chips").addEventListener("click", (event) => {
    const button = event.target.closest("[data-category]");
    if (!button) return;
    state.category = button.dataset.category;
    $("#category-chips").querySelectorAll("[data-category]").forEach((chip) => {
      chip.setAttribute("aria-pressed", String(chip.dataset.category === state.category));
    });
    renderCourses();
  });

  $("#course-search").addEventListener("input", (event) => {
    state.query = event.target.value;
    renderCourses();
  });

  $("#course-sort").addEventListener("change", (event) => {
    state.sort = event.target.value;
    renderCourses();
  });

  $("#course-grid").addEventListener("click", (event) => {
    const card = event.target.closest("[data-course-id]");
    if (card) openCourse(card.dataset.courseId);
  });

  $("#dialog-close").addEventListener("click", () => $("#course-dialog").close());
  $("#course-dialog").addEventListener("click", (event) => {
    if (event.target === event.currentTarget) event.currentTarget.close();
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "/" && !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)) {
      event.preventDefault();
      $("#course-search").focus();
    }
  });
}

async function init() {
  try {
    const response = await fetch("./data.json", { cache: "no-store" });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    state.data = await response.json();
    state.order = new Map(state.data.categories.map((category, index) => [category.name, index]));
    setStats(state.data.stats);
    renderCategoryChips();
    renderCourses();
    renderReferences();
    renderReleases();
    bindEvents();
  } catch (error) {
    const count = $("#result-count");
    count.textContent = "课程索引加载失败，请刷新页面或直接访问 GitHub 仓库。";
    $("#course-grid").innerHTML = `<p class="empty-state">无法读取 data.json：${escapeHtml(error.message)}</p>`;
  }
}

initTheme();
initJelly();
init();
