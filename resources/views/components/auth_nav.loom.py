<nav class="sticky top-0 z-20 border-b border-zinc-800 bg-zinc-950/80 backdrop-blur px-6 py-4">
    <div class="max-w-5xl mx-auto flex items-center justify-between">
        @include('components.app_logo')
        <div class="flex items-center gap-4 text-sm">
            <a href="/dashboard" data-q-link class="text-zinc-300 hover:text-white transition">Dashboard</a>
            <a href="/profile" data-q-link class="text-zinc-300 hover:text-white transition">Profile</a>
            <a href="/settings/password" data-q-link class="text-zinc-300 hover:text-white transition">Password</a>
            <a href="/settings/appearance" data-q-link class="text-zinc-300 hover:text-white transition">Appearance</a>
            <form method="POST" action="/logout" data-q-form>
                <button type="submit"
                    class="rounded-lg border border-zinc-700 px-3 py-1.5 text-zinc-300 hover:bg-zinc-800 transition">
                    Log out
                </button>
            </form>
        </div>
    </div>
</nav>
