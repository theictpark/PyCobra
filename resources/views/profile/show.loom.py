<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Profile & Settings — Zephyr</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>

<body class="min-h-screen bg-zinc-950 text-zinc-100">
    <nav class="sticky top-0 z-20 border-b border-zinc-800 bg-zinc-950/80 backdrop-blur px-6 py-4">
        <div class="max-w-5xl mx-auto flex items-center justify-between">
            <a href="/dashboard" data-q-link class="font-bold text-amber-300 tracking-wide">PyCobra Zephyr</a>
            <div class="flex items-center gap-4 text-sm">
                <a href="/dashboard" data-q-link class="text-zinc-300 hover:text-white transition">Dashboard</a>
                <form method="POST" action="/logout" data-q-form>
                    <button type="submit"
                        class="rounded-lg border border-zinc-700 px-3 py-1.5 text-zinc-300 hover:bg-zinc-800 transition">
                        Log out
                    </button>
                </form>
            </div>
        </div>
    </nav>

    <main class="max-w-4xl mx-auto px-6 py-8 space-y-6">
        <!-- Profile Header Card -->
        <section class="overflow-hidden rounded-2xl border border-zinc-800 bg-zinc-900/60">
            <div class="h-36 bg-gradient-to-r from-amber-500/20 via-zinc-900 to-zinc-800"></div>
            <div class="px-6 pb-6 -mt-12 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
                <div class="flex items-end gap-4">
                    <div
                        class="h-24 w-24 rounded-2xl border-4 border-zinc-950 bg-zinc-800 flex items-center justify-center text-2xl font-bold text-amber-300 shadow-lg overflow-hidden">
                        @if (profile.avatar_url)
                            <img src="{{ profile.avatar_url }}" alt="{{ user.name }}" class="h-full w-full object-cover">
                        @else
                            {{ user.name }}
                        @endif
                    </div>
                    <div class="pb-1">
                        <h1 class="text-2xl font-bold text-white">{{ user.name }}</h1>
                        <p class="text-sm text-zinc-400">{{ user.email }}</p>
                    </div>
                </div>
                @if (profile.username)
                <span class="rounded-full border border-amber-500/30 bg-amber-500/10 px-3 py-1 text-xs font-medium text-amber-300">
                    @{{ profile.username }}
                </span>
                @endif
            </div>
        </section>

        <form method="POST" action="/profile" data-q-form class="space-y-6">
            @if (error)
            <div class="rounded-xl border border-red-500/40 bg-red-500/10 px-4 py-3 text-sm text-red-300">
                {{ error }}
            </div>
            @endif

            @if (success)
            <div class="rounded-xl border border-emerald-500/40 bg-emerald-500/10 px-4 py-3 text-sm text-emerald-300">
                {{ success }}
            </div>
            @endif

            <!-- Public Profile -->
            <section class="rounded-2xl border border-zinc-800 bg-zinc-900/60 p-6 space-y-4">
                <div>
                    <h2 class="text-lg font-semibold text-white">Public Profile</h2>
                    <p class="text-xs text-zinc-400">This information will be displayed publicly on your profile.</p>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Username</label>
                        <input type="text" name="username" value="{{ profile.username }}" placeholder="johndoe"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Website</label>
                        <input type="text" name="website" value="{{ profile.website }}" placeholder="https://example.com"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                </div>

                <div>
                    <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Bio</label>
                    <textarea name="bio" rows="3" placeholder="Tell us a little about yourself..."
                        class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">{{ profile.bio }}</textarea>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Avatar URL</label>
                        <input type="text" name="avatar_url" value="{{ profile.avatar_url }}" placeholder="https://..."
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Cover URL</label>
                        <input type="text" name="cover_url" value="{{ profile.cover_url }}" placeholder="https://..."
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                </div>
            </section>

            <!-- Personal Details -->
            <section class="rounded-2xl border border-zinc-800 bg-zinc-900/60 p-6 space-y-4">
                <div>
                    <h2 class="text-lg font-semibold text-white">Personal Details</h2>
                    <p class="text-xs text-zinc-400">Private contact and demographic information.</p>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Phone</label>
                        <input type="text" name="phone" value="{{ profile.phone }}"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Date of Birth</label>
                        <input type="date" name="date_of_birth" value="{{ profile.date_of_birth }}"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Gender</label>
                        <input type="text" name="gender" value="{{ profile.gender }}"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Location</label>
                        <input type="text" name="location" value="{{ profile.location }}"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                </div>
            </section>

            <!-- Preferences & Security -->
            <section class="rounded-2xl border border-zinc-800 bg-zinc-900/60 p-6 space-y-4">
                <div>
                    <h2 class="text-lg font-semibold text-white">Preferences & Security</h2>
                    <p class="text-xs text-zinc-400">Customize your localization, theme, and account security.</p>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Timezone</label>
                        <input type="text" name="timezone" value="{{ profile.timezone }}"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Language</label>
                        <input type="text" name="language" value="{{ profile.language }}"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                    <div>
                        <label class="block text-xs font-medium uppercase tracking-wider text-zinc-400 mb-1.5">Theme</label>
                        <input type="text" name="theme" value="{{ profile.theme }}"
                            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                    </div>
                </div>

                <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 pt-2 text-sm">
                    <label class="flex items-center gap-3 rounded-xl border border-zinc-800 bg-zinc-950/60 p-3.5 text-zinc-300 cursor-pointer">
                        <input type="checkbox" name="notifications_enabled" value="1" {{ notif_checked }}
                            class="h-4 w-4 rounded border-zinc-700 bg-zinc-950 text-amber-400">
                        <span>Notifications</span>
                    </label>
                    <label class="flex items-center gap-3 rounded-xl border border-zinc-800 bg-zinc-950/60 p-3.5 text-zinc-300 cursor-pointer">
                        <input type="checkbox" name="email_notifications" value="1" {{ email_notif_checked }}
                            class="h-4 w-4 rounded border-zinc-700 bg-zinc-950 text-amber-400">
                        <span>Email Alerts</span>
                    </label>
                    <label class="flex items-center gap-3 rounded-xl border border-zinc-800 bg-zinc-950/60 p-3.5 text-zinc-300 cursor-pointer">
                        <input type="checkbox" name="two_factor_enabled" value="1" {{ tfa_checked }}
                            class="h-4 w-4 rounded border-zinc-700 bg-zinc-950 text-amber-400">
                        <span>Two-Factor Auth</span>
                    </label>
                </div>
            </section>

            <div class="flex justify-end">
                <button type="submit"
                    class="rounded-xl bg-amber-400 px-6 py-2.5 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition shadow-lg">
                    Save Changes
                </button>
            </div>
        </form>
    </main>
</body>

</html>
