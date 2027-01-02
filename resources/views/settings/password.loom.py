@extends('layout.app')

@section('title')Password Settings — Zephyr@endsection

@section('nav')
    @include('components.auth_nav')
@endsection

@section('content')
    <div class="max-w-2xl mx-auto">
        <h1 class="text-2xl font-bold text-white mb-1">Update Password</h1>
        <p class="text-sm text-zinc-400 mb-6">Ensure your account is using a long, random password to stay secure.</p>

        <form method="POST" action="/settings/password" data-q-form
            class="space-y-4 rounded-2xl border border-zinc-800 bg-zinc-900/60 p-6">
            @include('components.alerts')

            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Current Password</label>
                <input type="password" name="current_password" required
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>
            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">New Password</label>
                <input type="password" name="password" required
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>
            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Confirm Password</label>
                <input type="password" name="password_confirmation" required
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>

            <button type="submit"
                class="rounded-xl bg-amber-400 px-5 py-2.5 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition">
                Save Password
            </button>
        </form>
    </div>
@endsection
