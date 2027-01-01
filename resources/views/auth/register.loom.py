<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Register — Zephyr</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>

<body class="min-h-screen bg-zinc-950 text-zinc-100 flex items-center justify-center p-6">
    <main class="w-full max-w-md">
        <div class="text-center mb-6">
            <span class="text-xs font-semibold uppercase tracking-widest text-amber-300">Zephyr Auth</span>
            <h1 class="text-2xl font-bold text-white mt-1">Create a new account</h1>
        </div>

        <form method="POST" action="/register" data-q-form
            class="space-y-4 rounded-xl border border-zinc-800 bg-zinc-900/70 p-6 shadow-xl">
            @if (error)
            <div class="rounded-lg border border-red-500/40 bg-red-500/10 px-4 py-3 text-sm text-red-300">
                {{ error }}
            </div>
            @endif

            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Name</label>
                <input type="text" name="name" required autofocus
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>

            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Email</label>
                <input type="email" name="email" required
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>

            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Password</label>
                <input type="password" name="password" required
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>

            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Confirm Password</label>
                <input type="password" name="password_confirmation" required
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>

            <button type="submit"
                class="w-full rounded-lg bg-amber-400 px-4 py-2.5 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition">
                Register
            </button>

            <p class="text-center text-sm text-zinc-400 pt-2">
                Already registered?
                <a href="/login" data-q-link class="text-amber-300 hover:underline">Log in</a>
            </p>
        </form>
    </main>
</body>

</html>
