<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard — Zephyr</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>

<body class="min-h-screen bg-zinc-950 text-zinc-100">
    <nav class="border-b border-zinc-800 bg-zinc-900/70 px-6 py-4">
        <div class="max-w-5xl mx-auto flex items-center justify-between">
            <span class="font-bold text-amber-300 tracking-wide">PyCobra Zephyr</span>
            <div class="flex items-center gap-4 text-sm">
                <a href="/profile" data-q-link class="text-zinc-300 hover:text-white">Profile</a>
                <span class="text-zinc-300">{{ user.name }}</span>
                <form method="POST" action="/logout" data-q-form>
                    <button type="submit"
                        class="rounded-lg border border-zinc-700 px-3 py-1.5 text-zinc-300 hover:bg-zinc-800 transition">
                        Log out
                    </button>
                </form>
            </div>
        </div>
    </nav>

    <main class="max-w-5xl mx-auto p-8">
        <div class="rounded-xl border border-zinc-800 bg-zinc-900/60 p-6">
            <h1 class="text-2xl font-bold text-white">Welcome back, {{ user.name }}!</h1>
            <p class="text-zinc-400 text-sm mt-1">You are logged in as <span class="text-amber-300">{{ user.email }}</span>.</p>
            <div class="mt-4 flex items-center gap-2 text-xs">
                <span class="rounded-full bg-amber-500/10 px-2.5 py-1 text-amber-300">
                    @if (user.is_admin) Admin @else User @endif
                </span>
                <span class="rounded-full bg-emerald-500/10 px-2.5 py-1 text-emerald-300">
                    @if (user.is_active) Active @else Inactive @endif
                </span>
            </div>
        </div>
    </main>
</body>

</html>
