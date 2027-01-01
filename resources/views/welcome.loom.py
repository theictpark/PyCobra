<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ app_name }} — Python MVC Framework</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>

<body
    class="min-h-screen bg-zinc-950 bg-[radial-gradient(circle_at_top,_#1b1812_0%,_#09090b_55%)] text-zinc-100 flex flex-col">
    @include('layout.header')
    <div class="flex-1 flex items-center justify-center px-5 py-10">
    <main class="w-full max-w-4xl text-center">
        <div
            class="mx-auto mb-6 h-40 w-40 rounded-full bg-gradient-to-br from-amber-400/50 to-amber-500/10 p-1.5 shadow-[0_0_40px_rgba(212,175,55,0.2)]">
            <img src="/static/cobra.png" alt="{{ app_name }} Logo" class="h-full w-full rounded-full object-cover">
        </div>
        <span
            class="mb-4 inline-block rounded-full border border-amber-500/30 bg-amber-500/10 px-3.5 py-1 text-xs font-medium uppercase tracking-widest text-amber-300">
            PyCobra Ecosystem
        </span>
        <h1
            class="mb-3 bg-gradient-to-r from-white to-amber-300 bg-clip-text text-4xl font-extrabold tracking-tight text-transparent sm:text-5xl">
            Welcome to {{ app_name }}
        </h1>
        <p class="mx-auto mb-10 max-w-xl text-base leading-relaxed text-zinc-400 sm:text-lg">
            {{ tagline }}
        </p>

        <section class="grid grid-cols-1 gap-4 text-left sm:grid-cols-2 lg:grid-cols-4">
            <div
                class="rounded-2xl border border-amber-500/20 bg-zinc-900/90 p-5 transition hover:-translate-y-1 hover:border-amber-400/60">
                <h3 class="mb-1.5 text-base font-semibold text-amber-300">MVC &amp; Routing</h3>
                <p class="text-sm leading-relaxed text-zinc-400">
                    Expressive routes, controllers, middleware pipeline, static assets, and <code
                        class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">view()</code> engine.
                </p>
            </div>
            <div
                class="rounded-2xl border border-amber-500/20 bg-zinc-900/90 p-5 transition hover:-translate-y-1 hover:border-amber-400/60">
                <h3 class="mb-1.5 text-base font-semibold text-amber-300">Cobra CLI</h3>
                <p class="text-sm leading-relaxed text-zinc-400">
                    Run <code class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">python cobra.py serve</code>
                    or <code class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">dev</code> with instant
                    auto-reload.
                </p>
            </div>
            <div
                class="rounded-2xl border border-amber-500/20 bg-zinc-900/90 p-5 transition hover:-translate-y-1 hover:border-amber-400/60">
                <h3 class="mb-1.5 text-base font-semibold text-amber-300">CobraEntity (EF Core)</h3>
                <p class="text-sm leading-relaxed text-zinc-400">
                    <code class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">DbContext</code> &amp; <code
                        class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">DbSet</code> powered by <code
                        class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">py-linq</code>, UUID keys, and
                    <code class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">include()</code>.
                </p>
            </div>
            <div
                class="rounded-2xl border border-amber-500/20 bg-zinc-900/90 p-5 transition hover:-translate-y-1 hover:border-amber-400/60">
                <h3 class="mb-1.5 text-base font-semibold text-amber-300">SQLite &amp; MySQL</h3>
                <p class="text-sm leading-relaxed text-zinc-400">
                    Switchable database drivers via <code
                        class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">config/database.py</code> and <code
                        class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">bootstrap/app.py</code>.
                </p>
            </div>
        </section>

        <footer class="mt-10 text-sm text-zinc-500">
            Edit <code class="rounded bg-amber-500/10 px-1.5 py-0.5 text-amber-300">resources/views/welcome.html</code>
            to customize this page.
        </footer>
    </main>
    </div>
</body>

</html>