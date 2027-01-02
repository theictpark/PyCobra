@extends('layout.app')

@section('title')Dashboard — Zephyr@endsection

@section('nav')
@include('components.auth_nav')
@endsection

@section('content')
<div class="text-center mb-6">
    @include('components.app_logo')
    <h1 class="text-2xl font-bold text-white mt-1">Forgot your password?</h1>
    <p class="text-sm text-zinc-400 mt-1">Enter your email and we will generate a reset link.</p>
</div>

<form method="POST" action="/forgot-password" data-q-form
    class="space-y-4 rounded-xl border border-zinc-800 bg-zinc-900/70 p-6 shadow-xl">
    @if (error)
    <div class="rounded-lg border border-red-500/40 bg-red-500/10 px-4 py-3 text-sm text-red-300">
        {{ error }}
    </div>
    @endif

    @if (reset_token)
    <div class="rounded-lg border border-emerald-500/40 bg-emerald-500/10 px-4 py-3 text-sm text-emerald-300">
        Reset link ready:
        <a href="/reset-password/{{ reset_token }}" data-q-link class="underline font-semibold text-amber-300">
            Click here to reset password
        </a>
    </div>
    @endif

    <div>
        <label class="block text-sm font-medium text-zinc-300 mb-1">Email</label>
        <input type="email" name="email" required autofocus
            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
    </div>

    <button type="submit"
        class="w-full rounded-lg bg-amber-400 px-4 py-2.5 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition">
        Email Password Reset Link
    </button>

    <p class="text-center text-sm text-zinc-400 pt-2">
        <a href="/login" data-q-link class="text-amber-300 hover:underline">Back to Log in</a>
    </p>
</form>
@endsection