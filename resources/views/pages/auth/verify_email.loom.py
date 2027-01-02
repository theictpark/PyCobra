@extends('layout.app')

@section('title')Dashboard — Zephyr@endsection

@section('nav')
@include('components.auth_nav')
@endsection

@section('content')
<div class="text-center mb-6">
    <span class="text-xs font-semibold uppercase tracking-widest text-amber-300">Zephyr Auth</span>
    <h1 class="text-2xl font-bold text-white mt-1">Verify your email address</h1>
</div>

<div class="space-y-4 rounded-xl border border-zinc-800 bg-zinc-900/70 p-6 shadow-xl text-sm text-zinc-300">
    <p>
        Thanks for signing up! Before getting started, could you verify your email address by clicking on the
        link we just emailed to you?
    </p>

    @if (status)
    <div class="rounded-lg border border-emerald-500/40 bg-emerald-500/10 px-4 py-3 text-emerald-300">
        {{ status }}
    </div>
    @endif

    <div class="flex items-center justify-between pt-2">
        <form method="POST" action="/verify-email" data-q-form>
            <button type="submit"
                class="rounded-lg bg-amber-400 px-4 py-2 font-semibold text-zinc-950 hover:bg-amber-300 transition">
                Resend Verification Email
            </button>
        </form>

        <form method="POST" action="/logout" data-q-form>
            <button type="submit" class="text-zinc-400 hover:text-white underline">
                Log Out
            </button>
        </form>
    </div>
</div>
@endsection