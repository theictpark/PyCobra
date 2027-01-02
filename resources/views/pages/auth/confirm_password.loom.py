@extends('layout.app')

@section('title')Dashboard — Zephyr@endsection

@section('nav')
@include('components.auth_nav')
@endsection

@section('content')
<div class="text-center mb-6">
    @include('components.app_logo')
    <h1 class="text-2xl font-bold text-white mt-1">Confirm Password</h1>
    <p class="text-sm text-zinc-400 mt-1">Please confirm your password before continuing.</p>
</div>

<form method="POST" action="/confirm-password" data-q-form
    class="space-y-4 rounded-xl border border-zinc-800 bg-zinc-900/70 p-6 shadow-xl">
    @if (error)
    <div class="rounded-lg border border-red-500/40 bg-red-500/10 px-4 py-3 text-sm text-red-300">
        {{ error }}
    </div>
    @endif

    <div>
        <label class="block text-sm font-medium text-zinc-300 mb-1">Password</label>
        <input type="password" name="password" required autofocus
            class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
    </div>

    <button type="submit"
        class="w-full rounded-lg bg-amber-400 px-4 py-2.5 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition">
        Confirm
    </button>
</form>
@endsection