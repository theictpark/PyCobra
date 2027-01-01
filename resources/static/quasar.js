(() => {
    const Quasar = {
        state: {},

        bindAll(root = document) {
            // Reactive two-way binding: data-q-bind="key"
            root.querySelectorAll("[data-q-bind]").forEach((el) => {
                const key = el.getAttribute("data-q-bind");
                if (key in Quasar.state) {
                    el.value = Quasar.state[key];
                }
                el.addEventListener("input", (e) => {
                    Quasar.setState(key, e.target.value);
                });
            });

            // SPA-style link navigation: data-q-link
            root.querySelectorAll("a[data-q-link]").forEach((link) => {
                link.addEventListener("click", async (e) => {
                    e.preventDefault();
                    await Quasar.navigate(link.getAttribute("href"));
                });
            });

            // Async form submission: data-q-form
            root.querySelectorAll("form[data-q-form]").forEach((form) => {
                form.addEventListener("submit", async (e) => {
                    e.preventDefault();
                    const action = form.getAttribute("action") || window.location.href;
                    const method = (form.getAttribute("method") || "POST").toUpperCase();
                    const res = await fetch(action, {
                        method,
                        body: new URLSearchParams(new FormData(form)),
                    });
                    if (res.redirected) {
                        await Quasar.navigate(res.url);
                    } else {
                        const html = await res.text();
                        Quasar.swapBody(html);
                    }
                });
            });
        },

        setState(key, value) {
            Quasar.state[key] = value;
            document.querySelectorAll(`[data-q-text="${key}"]`).forEach((el) => {
                el.textContent = value;
            });
        },

        async navigate(url) {
            const res = await fetch(url);
            const html = await res.text();
            window.history.pushState({}, "", url);
            Quasar.swapBody(html);
        },

        swapBody(html) {
            const doc = new DOMParser().parseFromString(html, "text/html");
            document.title = doc.title;
            document.body.className = doc.body.className;
            document.body.innerHTML = doc.body.innerHTML;
            Quasar.bindAll(document);
        },
    };

    window.Quasar = Quasar;
    window.addEventListener("popstate", () => Quasar.navigate(window.location.href));
    document.addEventListener("DOMContentLoaded", () => Quasar.bindAll(document));
})();
