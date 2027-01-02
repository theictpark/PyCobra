@extends('layout.app')

@section('title')Appearance Settings — Zephyr@endsection

@section('nav')
    @include('components.auth_nav')
@endsection

@section('content')
    <div class="max-w-2xl mx-auto">
        <h1 class="text-2xl font-bold text-white mb-1">Appearance & Localization</h1>
        <p class="text-sm text-zinc-400 mb-6">Update the theme, language, and timezone for your account.</p>

        <form method="POST" action="/settings/appearance" data-q-form
            class="space-y-4 rounded-2xl border border-zinc-800 bg-zinc-900/60 p-6">
            @include('components.alerts')

            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Theme</label>
                <input type="text" name="theme" value="{{ profile.theme }}" placeholder="dark"
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>
            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Language</label>
                <input type="text" name="language" value="{{ profile.language }}" placeholder="en"
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>
            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Timezone</label>
                <input type="text" name="timezone" value="{{ profile.timezone }}" placeholder="UTC"
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>

            <button type="submit"
                class="rounded-xl bg-amber-400 px-5 py-2.5 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition">
                Save Preferences
            </button>
        </form>
    </div>
@endsection
